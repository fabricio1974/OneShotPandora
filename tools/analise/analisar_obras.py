"""
Analisador acústico do Music RPG — versão 2 (obras / animes).

Novidades em relação ao analisar_catalogo_ordenado.py:
  * baixa 2 (configurável) músicas por vez, com intervalo mínimo GLOBAL entre pedidos ao YouTube
    e pausa automática com espera crescente quando o YouTube limita (não tenta contornar o bloqueio);
  * baixa só os primeiros DURACAO_MAXIMA_S segundos (menos tráfego, menos chance de limite);
  * filtra por grupo (ex.: --grupos t-frieren,t-aot) ou só as trilhas de obras (--so-obras);
  * detecção de voz: PANNs (opcional, bom) + indício heurístico (sempre disponível);
  * loudness (LUFS), tempo alternativo e densidade de ataques para evitar erro de oitava no BPM;
  * o resultado vem indexado pelo 'k' do catálogo, no mesmo formato do arquivo anterior + campos novos.

Uso:
  python analisar_obras.py --so-obras
  python analisar_obras.py --grupos t-frieren,t-mia --downloads 2 --analises 3
Dependências: pip install numpy librosa yt-dlp soundfile pyloudnorm
Opcional (voz de verdade): pip install panns-inference   (baixa o modelo na 1ª execução)
"""
import os
import sys
import json
import glob
import time
import random
import argparse
import threading
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, wait, FIRST_COMPLETED
import numpy as np
import librosa
import yt_dlp
from yt_dlp.utils import download_range_func

ARQUIVO_CATALOGO = "musicas.json"
PASTA_SAIDA = "analise_acustica"   # cria lote_001.json, lote_002.json... (até 100 faixas cada) + compacto/ + indice.json
FAIXAS_POR_LOTE = 100
ARQUIVO_CACHE_DURACOES = "cache_duracoes_obras.json"
PASTA_TEMP = "temp_audio"

DOWNLOADS_SIMULTANEOS = 2          # 1 = mais seguro; 2-3 = mais rápido (maior chance de limite do YouTube)
ANALISES_SIMULTANEAS = max(2, (os.cpu_count() or 4) - 1)   # processos de CPU (usa os núcleos que tiver)
INTERVALO_MIN_ENTRE_PEDIDOS_S = 3.0  # vale para TODAS as threads juntas
INTERVALO_MAX_ENTRE_PEDIDOS_S = 6.0
DURACAO_MAXIMA_S = int(os.environ.get('MRPG_DUR', 120))             # baixa/analisa só os primeiros N segundos (120 basta para classificar; use --duracao 300 p/ mais)
JANELA_SEGUNDOS = 15
ESPERA_BLOQUEIO_INICIAL_S = 120    # 1ª espera ao ser limitado; dobra a cada novo limite (teto 30 min)
USAR_COOKIES_FIREFOX = False       # só liga se você apertar ENTER no aviso (sua própria sessão)
PERFIL_FIREFOX = None
GRUPOS_OBRAS = ["t-frieren", "t-aot", "t-ousama", "t-mia", "t-dororo", "t-tpn", "t-madoka", "t-monster", "t-atla", "t-korra"]

NOTAS = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

# Perfis de Krumhansl-Schmuckler para estimar tonalidade (Maior / Menor)
PERFIL_MAIOR = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
PERFIL_MENOR = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])



def formatar_tempo(segundos):
    if segundos is None:
        return "??:??"
    return f"{int(segundos // 60):02d}:{int(segundos % 60):02d}"


def estimar_tonalidade(chroma_medio):
    """Usa correlação de Krumhansl-Schmuckler para estimar tom e modo (maior/menor)."""
    if np.std(chroma_medio) < 1e-9:
        return "C", "desconhecido", 0.0

    melhor_corr = -2.0
    melhor_nota = "C"
    melhor_modo = "maior"

    for i in range(12):
        rot_maior = np.roll(PERFIL_MAIOR, i)
        corr_maior = float(np.corrcoef(chroma_medio, rot_maior)[0, 1])
        if corr_maior > melhor_corr:
            melhor_corr = corr_maior
            melhor_nota = NOTAS[i]
            melhor_modo = "maior"

        rot_menor = np.roll(PERFIL_MENOR, i)
        corr_menor = float(np.corrcoef(chroma_medio, rot_menor)[0, 1])
        if corr_menor > melhor_corr:
            melhor_corr = corr_menor
            melhor_nota = NOTAS[i]
            melhor_modo = "menor"

    return melhor_nota, melhor_modo, round(melhor_corr, 3)


def calcular_indice_repeticao(lista_vetores_mfcc):
    """Mede quão parecidos os trechos são entre si (0 = varia muito, 1 = loop idêntico)."""
    if len(lista_vetores_mfcc) < 2:
        return 1.0
    matriz = np.array(lista_vetores_mfcc)
    normas = np.linalg.norm(matriz, axis=1, keepdims=True) + 1e-9
    norm_m = matriz / normas
    sim = np.dot(norm_m, norm_m.T)
    triangulo = sim[np.triu_indices(len(lista_vetores_mfcc), k=1)]
    return round(float(np.mean(triangulo)), 3)


def analisar_audio_completo(caminho_wav):
    """Função executada em paralelo nos workers de CPU."""
    y, sr = librosa.load(caminho_wav, sr=22050, duration=DURACAO_MAXIMA_S)
    duracao_analisada = float(librosa.get_duration(y=y, sr=sr))

    # --- 1. SILÊNCIO INICIAL E FINAL ---
    _, intervalo_ativo = librosa.effects.trim(y, top_db=35)
    inicio_som_s = round(float(intervalo_ativo[0] / sr), 2)
    fim_som_s = round(float(intervalo_ativo[1] / sr), 2)

    # --- 2. SEPARAÇÃO HARMÔNICO / PERCUSSIVO (HPSS) ---
    y_harm, y_perc = librosa.effects.hpss(y)
    rms_harm = float(np.sqrt(np.mean(y_harm ** 2)))
    rms_perc = float(np.sqrt(np.mean(y_perc ** 2)))
    total_hp = rms_harm + rms_perc + 1e-9
    razao_percussivo = round(rms_perc / total_hp, 3)
    razao_harmonico = round(rms_harm / total_hp, 3)

    # --- 3. RITMO, PULSO E ATAQUES ---
    onset_env = librosa.onset.onset_strength(y=y, sr=sr)
    tempo, batidas = librosa.beat.beat_track(onset_envelope=onset_env, sr=sr)
    bpm = float(np.atleast_1d(tempo)[0])

    onsets_frames = librosa.onset.onset_detect(onset_envelope=onset_env, sr=sr)
    densidade_onsets_por_s = round(len(onsets_frames) / max(duracao_analisada, 1e-6), 3)
    forca_onset_media = round(float(np.mean(onset_env)), 3)
    forca_onset_p90 = round(float(np.percentile(onset_env, 90)), 3)

    if len(batidas) > 3:
        tempos_batidas = librosa.frames_to_time(batidas, sr=sr)
        intervalos = np.diff(tempos_batidas)
        cv = float(np.std(intervalos) / (np.mean(intervalos) + 1e-9))
        regularidade_pulso = round(max(0.0, min(1.0, 1.0 - cv)), 3)
    else:
        regularidade_pulso = 0.0

    # --- 4. ESPECTRO E TEXTURA ---
    stft = np.abs(librosa.stft(y))
    freqs = librosa.fft_frequencies(sr=sr)

    centroide = librosa.feature.spectral_centroid(S=stft, sr=sr)[0]
    largura_banda = librosa.feature.spectral_bandwidth(S=stft, sr=sr)[0]
    rolloff_85 = librosa.feature.spectral_rolloff(S=stft, sr=sr, roll_percent=0.85)[0]
    rolloff_95 = librosa.feature.spectral_rolloff(S=stft, sr=sr, roll_percent=0.95)[0]
    flatness = librosa.feature.spectral_flatness(S=stft)[0]
    zcr = librosa.feature.zero_crossing_rate(y=y)[0]
    contraste = librosa.feature.spectral_contrast(S=stft, sr=sr)

    e_sub = float(np.mean(stft[freqs < 80]))
    e_grave = float(np.mean(stft[(freqs >= 80) & (freqs < 250)]))
    e_med_grave = float(np.mean(stft[(freqs >= 250) & (freqs < 800)]))
    e_med_agudo = float(np.mean(stft[(freqs >= 800) & (freqs < 3000)]))
    e_agudo = float(np.mean(stft[freqs >= 3000]))
    total_bandas = e_sub + e_grave + e_med_grave + e_med_agudo + e_agudo + 1e-9

    bandas_norm = {
        "sub_grave": round(e_sub / total_bandas, 3),
        "grave": round(e_grave / total_bandas, 3),
        "medio_grave": round(e_med_grave / total_bandas, 3),
        "medio_agudo": round(e_med_agudo / total_bandas, 3),
        "agudo_brilho": round(e_agudo / total_bandas, 3),
    }
    indice_extremos = round(bandas_norm["sub_grave"] + bandas_norm["agudo_brilho"], 3)

    # --- 5. HARMONIA, TONALIDADE E TIMBRE ---
    chroma = librosa.feature.chroma_cqt(y=y_harm, sr=sr)
    chroma_medio = np.mean(chroma, axis=1)
    nota_dominante = NOTAS[int(np.argmax(chroma_medio))]
    tom_nota, tom_modo, tom_confianca = estimar_tonalidade(chroma_medio)

    tonnetz = librosa.feature.tonnetz(chroma=chroma)
    tonnetz_medio = [round(float(v), 4) for v in np.mean(tonnetz, axis=1)]

    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    mfcc_media = [round(float(v), 3) for v in np.mean(mfcc, axis=1)]
    mfcc_desvio = [round(float(v), 3) for v in np.std(mfcc, axis=1)]

    # --- 6. DINÂMICA GLOBAL ---
    rms_frames = librosa.feature.rms(S=stft)[0]
    rms_p10 = float(np.percentile(rms_frames, 10))
    rms_p50 = float(np.percentile(rms_frames, 50))
    rms_p90 = float(np.percentile(rms_frames, 90))
    faixa_dinamica_db = round(float(20 * np.log10((rms_p90 + 1e-9) / (rms_p10 + 1e-9))), 2)

    meio = len(rms_frames) // 2
    if meio > 0:
        diff_metades = float(np.mean(rms_frames[meio:]) - np.mean(rms_frames[:meio]))
        if diff_metades > 0.015:
            tendencia_energia = "crescente"
        elif diff_metades < -0.015:
            tendencia_energia = "decrescente"
        else:
            tendencia_energia = "estavel"
    else:
        tendencia_energia = "estavel"

    # --- 7. ANÁLISE POR TRECHOS (A CADA JANELA_SEGUNDOS) ---
    amostras_por_janela = int(JANELA_SEGUNDOS * sr)
    trechos_brutos = []
    mfccs_trechos = []

    for inicio_amostra in range(0, len(y), amostras_por_janela):
        fatia = y[inicio_amostra : inicio_amostra + amostras_por_janela]
        if len(fatia) < 3 * sr:
            continue

        fatia_perc = y_perc[inicio_amostra : inicio_amostra + len(fatia)]
        fatia_harm = y_harm[inicio_amostra : inicio_amostra + len(fatia)]

        inicio_s = round(inicio_amostra / sr)
        fim_s = round((inicio_amostra + len(fatia)) / sr)

        rms_t = float(np.mean(librosa.feature.rms(y=fatia)))
        freq_t = float(np.mean(librosa.feature.spectral_centroid(y=fatia, sr=sr)))
        chroma_t = np.mean(librosa.feature.chroma_cqt(y=fatia_harm, sr=sr), axis=1)
        nota_t = NOTAS[int(np.argmax(chroma_t))]

        hp_p = float(np.sqrt(np.mean(fatia_perc ** 2)))
        hp_h = float(np.sqrt(np.mean(fatia_harm ** 2)))
        perc_t = round(hp_p / (hp_p + hp_h + 1e-9), 3)

        mfcc_t = np.mean(librosa.feature.mfcc(y=fatia, sr=sr, n_mfcc=13), axis=1)
        mfccs_trechos.append(mfcc_t)

        trechos_brutos.append({
            "inicio_s": inicio_s,
            "fim_s": fim_s,
            "tempo": f"{formatar_tempo(inicio_s)}-{formatar_tempo(fim_s)}",
            "energia_rms": round(rms_t, 4),
            "frequencia_media_hz": round(freq_t, 1),
            "nota_dominante": nota_t,
            "razao_percussivo": perc_t,
        })

    energias = [t["energia_rms"] for t in trechos_brutos]
    p30 = float(np.percentile(energias, 30)) if energias else 0.0
    p75 = float(np.percentile(energias, 75)) if energias else 0.0

    for t in trechos_brutos:
        if t["energia_rms"] >= p75:
            t["momento"] = "Clímax"
        elif t["energia_rms"] <= p30:
            t["momento"] = "Calma"
        else:
            t["momento"] = "Moderado"

    trecho_climax = max(trechos_brutos, key=lambda t: t["energia_rms"]) if trechos_brutos else None
    trecho_calmo = min(trechos_brutos, key=lambda t: t["energia_rms"]) if trechos_brutos else None
    indice_repeticao = calcular_indice_repeticao(mfccs_trechos)

    return {
        "duracao_analisada_s": round(duracao_analisada, 1),
        "inicio_som_s": inicio_som_s,
        "fim_som_s": fim_som_s,
        "ritmo": {
            "bpm": round(bpm, 1),
            "densidade_onsets_por_s": densidade_onsets_por_s,
            "forca_onset_media": forca_onset_media,
            "forca_onset_p90": forca_onset_p90,
            "regularidade_pulso": regularidade_pulso,
        },
        "textura": {
            "razao_percussivo": razao_percussivo,
            "razao_harmonico": razao_harmonico,
            "zcr_media": round(float(np.mean(zcr)), 4),
            "zcr_desvio": round(float(np.std(zcr)), 4),
            "flatness_media": round(float(np.mean(flatness)), 5),
            "flatness_p90": round(float(np.percentile(flatness, 90)), 5),
        },
        "espectro": {
            "centroide_hz_media": round(float(np.mean(centroide)), 1),
            "centroide_hz_desvio": round(float(np.std(centroide)), 1),
            "largura_banda_hz_media": round(float(np.mean(largura_banda)), 1),
            "rolloff_85_hz_media": round(float(np.mean(rolloff_85)), 1),
            "rolloff_95_hz_media": round(float(np.mean(rolloff_95)), 1),
            "bandas": bandas_norm,
            "indice_extremos": indice_extremos,
            "contraste_espectral": [round(float(v), 2) for v in np.mean(contraste, axis=1)],
        },
        "harmonia": {
            "nota_dominante": nota_dominante,
            "tonalidade": f"{tom_nota} {tom_modo}",
            "modo": tom_modo,
            "confianca_tonalidade": tom_confianca,
            "chroma_medio": [round(float(v), 3) for v in chroma_medio],
            "tonnetz_medio": tonnetz_medio,
        },
        "dinamica": {
            "rms_media": round(float(np.mean(rms_frames)), 4),
            "rms_desvio": round(float(np.std(rms_frames)), 4),
            "rms_p10": round(rms_p10, 4),
            "rms_p50": round(rms_p50, 4),
            "rms_p90": round(rms_p90, 4),
            "faixa_dinamica_db": faixa_dinamica_db,
            "tendencia_energia": tendencia_energia,
            "pico_climax_s": trecho_climax["inicio_s"] if trecho_climax else 0,
            "momento_mais_calmo_s": trecho_calmo["inicio_s"] if trecho_calmo else 0,
            "indice_repeticao": indice_repeticao,
        },
        "timbre": {
            "mfcc_media": mfcc_media,
            "mfcc_desvio": mfcc_desvio,
        },
        "trechos": trechos_brutos,
    }

# ---------------------------------------------------------------- campos novos
_PANNS = {"modelo": None, "tentou": False}
CLASSES_VOZ = ["Singing", "Choir", "Vocal music", "A capella", "Male singing", "Female singing", "Child singing",
               "Chant", "Humming", "Yodeling", "Rapping", "Speech", "Male speech, man speaking", "Female speech, woman speaking"]



def modelo_disponivel():
    p = os.path.join(os.path.expanduser("~"), "panns_data")
    m, c = os.path.join(p, "Cnn14_mAP=0.431.pth"), os.path.join(p, "class_labels_indices.csv")
    return os.path.exists(m) and os.path.getsize(m) >= 3e8 and os.path.exists(c) and os.path.getsize(c) > 1000


PASTA_VOZ = "temp_voz"   # áudios guardados até o modelo de voz ficar pronto


def baixar_modelo_em_segundo_plano():
    """Baixa o modelo de voz numa thread, com retomada e novas tentativas, enquanto as faixas são analisadas."""
    def tarefa():
        tent = 0
        while not modelo_disponivel() and tent < 200:
            tent += 1
            if preparar_panns():
                break
            time.sleep(30)
    t = threading.Thread(target=tarefa, daemon=True)
    t.start()
    return t


def preparar_panns():
    """O panns-inference baixa seus arquivos com 'wget', que o Windows não tem. Baixamos aqui, uma vez, com Python puro."""
    import urllib.request
    pasta = os.path.join(os.path.expanduser("~"), "panns_data")
    os.makedirs(pasta, exist_ok=True)
    itens = [("class_labels_indices.csv", 1000,
              "https://raw.githubusercontent.com/qiuqiangkong/audioset_tagging_cnn/master/metadata/class_labels_indices.csv"),
             ("Cnn14_mAP=0.431.pth", 3e8,
              "https://zenodo.org/record/3987831/files/Cnn14_mAP%3D0.431.pth?download=1")]
    for nome, minimo, url in itens:
        destino = os.path.join(pasta, nome)
        if os.path.exists(destino) and os.path.getsize(destino) >= minimo:
            continue
        print(f"Baixando {nome} para {pasta} (só na 1ª vez)...", flush=True)
        tmp = destino + ".part"
        try:
            ja = os.path.getsize(tmp) if os.path.exists(tmp) else 0
            req = urllib.request.Request(url, headers={"Range": f"bytes={ja}-"} if ja else {})
            with urllib.request.urlopen(req, timeout=60) as r, open(tmp, "ab" if ja and r.status == 206 else "wb") as f:
                parcial = r.status == 206
                ja = ja if parcial else 0
                total = ja + int(r.headers.get("Content-Length") or 0)
                feito = ja
                marco = int(10 * feito / total) if total else 0
                while True:
                    bloco = r.read(1 << 20)
                    if not bloco:
                        break
                    f.write(bloco)
                    feito += len(bloco)
                    if total and int(10 * feito / total) > marco:
                        marco = int(10 * feito / total)
                        print(f"  [modelo de voz] {10 * marco}% ({feito / 1e6:.0f}/{total / 1e6:.0f} MB)", flush=True)
            os.replace(tmp, destino)
        except Exception as e:
            print(f"\n  não consegui baixar {nome}: {e}\n  Baixe manualmente em: {url}\n  e salve em: {destino}")
            return False
    return True


def _carregar_panns():
    if _PANNS["tentou"]:
        return _PANNS["modelo"]
    _PANNS["tentou"] = True
    try:
        print("  carregando modelo de voz PANNs (na 1ª vez baixa ~300 MB; pode demorar)...", flush=True)
        import torch; torch.set_num_threads(1)
        from panns_inference import AudioTagging, labels
        _PANNS["modelo"] = (AudioTagging(checkpoint_path=None, device="cpu"), labels)
    except Exception as e:
        print(f"  (PANNs indisponível: {e}) usando só o indício heurístico de voz")
    return _PANNS["modelo"]


def analisar_voz(y, sr):
    """Retorna prob. de voz por PANNs (se instalado) e um indício heurístico (sempre)."""
    res = {}
    if os.environ.get("MRPG_SEMVOZ") == "1":
        return {"ignorada": True, "provavel_voz": None}
    h = librosa.effects.harmonic(y)
    S = np.abs(librosa.stft(h))
    f = librosa.fft_frequencies(sr=sr)
    banda = S[(f >= 200) & (f < 3500)].sum() / (S.sum() + 1e-9)
    # modulação lenta de f0 (vibrato/portamento) na faixa vocal em trechos curtos
    try:
        if _carregar_panns():
            raise RuntimeError('pyin dispensado: PANNs presente')
        seg = h[: min(len(h), 10 * sr)]
        f0, vf, _ = librosa.pyin(seg, fmin=80, fmax=1000, sr=sr, frame_length=2048)
        voz_frac = float(np.nanmean(vf)) if vf is not None else 0.0
        v = f0[~np.isnan(f0)]
        vib = float(np.std(np.diff(librosa.hz_to_midi(v)))) if len(v) > 20 else 0.0
    except Exception:
        voz_frac, vib = 0.0, 0.0
    res["heuristica"] = {"energia_banda_vocal": round(float(banda), 3), "fracao_pitch_estavel": round(voz_frac, 3),
                         "variacao_f0_semitons": round(vib, 3),
                         "aviso": "indício fraco; confirme por PANNs ou de ouvido"}
    m = _carregar_panns()
    if m:
        try:
            at, labels = m
            y32 = librosa.resample(y, orig_sr=sr, target_sr=32000)
            win = 10 * 32000
            probs = []
            idx = [labels.index(c) for c in CLASSES_VOZ if c in labels]
            for i in range(0, max(len(y32) - win // 2, 1), win):
                trecho = y32[i:i + win]
                if len(trecho) < 32000 * 3:
                    continue
                out, _ = at.inference(trecho[None, :])
                probs.append(float(max(out[0][idx])))
            if probs:
                res["panns_max"] = round(max(probs), 3)
                res["panns_media"] = round(float(np.mean(probs)), 3)
                res["trechos_com_voz_pct"] = round(100 * float(np.mean([p > 0.4 for p in probs])), 1)
        except Exception as e:
            res["panns_erro"] = str(e)
    p = res.get("panns_max")
    res["provavel_voz"] = (p is not None and p > 0.4) if p is not None else None
    return res


def analisar_extra(y, sr):
    ex = {}
    try:
        tempo2 = librosa.feature.rhythm.tempo(y=y, sr=sr)
        ex["bpm_alternativo"] = round(float(np.atleast_1d(tempo2)[0]), 1)
    except Exception:
        pass
    try:
        import pyloudnorm as pyln
        ex["lufs"] = round(float(pyln.Meter(sr).integrated_loudness(y.astype(np.float64))), 2)
    except Exception:
        pass
    return ex


_analisar_base = analisar_audio_completo


def analisar_audio_completo(caminho_wav):
    r = _analisar_base(caminho_wav)
    y, sr = librosa.load(caminho_wav, sr=22050, duration=DURACAO_MAXIMA_S)
    if os.environ.get("MRPG_SEMVOZ") == "1":
        r["voz"] = {"ignorada": True, "provavel_voz": None}
    elif modelo_disponivel():
        r["voz"] = analisar_voz(y, sr)
    else:
        import shutil
        os.makedirs(PASTA_VOZ, exist_ok=True)
        shutil.copy(caminho_wav, os.path.join(PASTA_VOZ, os.path.basename(caminho_wav)))   # guarda p/ a 2ª etapa
        r["voz"] = {"pendente": True, "provavel_voz": None}
    r["extra"] = analisar_extra(y, sr)
    return r


def so_voz(caminho_wav):
    y, sr = librosa.load(caminho_wav, sr=22050, duration=DURACAO_MAXIMA_S)
    return analisar_voz(y, sr)


# ---------------------------------------------------------------- rede (com cuidado com o YouTube)
_trava_ritmo = threading.Lock()
_ultimo_pedido = [0.0]
_estado_bloqueio = {"em_curso": False, "espera": ESPERA_BLOQUEIO_INICIAL_S, "cookies": USAR_COOKIES_FIREFOX}
_trava_bloqueio = threading.Lock()


def respeitar_intervalo():
    """Garante um intervalo mínimo entre pedidos, somando todas as threads."""
    with _trava_ritmo:
        agora = time.time()
        alvo = _ultimo_pedido[0] + random.uniform(INTERVALO_MIN_ENTRE_PEDIDOS_S, INTERVALO_MAX_ENTRE_PEDIDOS_S)
        if alvo > agora:
            time.sleep(alvo - agora)
        _ultimo_pedido[0] = time.time()


def eh_erro_bloqueio(msg):
    t = msg.lower()
    return any(s in t for s in ("sign in to confirm", "not a bot", "http error 429", "too many requests",
                                "confirm you're not a bot", "confirm you\u2019re not a bot"))


def tratar_bloqueio(msg, video_id):
    """Uma thread por vez trata o limite: avisa, espera (tempo crescente) e deixa você optar por usar seus cookies."""
    with _trava_bloqueio:
        print("\n" + "=" * 70)
        print("O YouTube limitou os pedidos (429/verificação). Pausando TODOS os downloads.")
        print(f"Motivo: {msg[:200]}")
        espera = _estado_bloqueio["espera"]
        print(f"Aguardando {espera // 60} min antes de tentar de novo. Nada é contornado: o script só espera.")
        print("Se quiser usar a sessão do seu Firefox (sua própria conta), digite 'cookies' + ENTER agora;")
        print("para encerrar, 'sair' + ENTER. Sem resposta, ele retoma sozinho.")
        print("=" * 70)
        resp = _ler_com_timeout(espera)
        if resp == "sair":
            return False
        if resp == "cookies":
            _estado_bloqueio["cookies"] = True
        _estado_bloqueio["espera"] = min(espera * 2, 1800)
        return True


def _ler_com_timeout(seg):
    resp = []
    t = threading.Thread(target=lambda: resp.append(sys.stdin.readline().strip().lower()), daemon=True)
    t.start()
    t.join(seg)
    return resp[0] if resp else ""


def opcoes_base_ytdlp():
    o = {"quiet": True, "no_warnings": True, "socket_timeout": 25, "retries": 2}
    if _estado_bloqueio["cookies"]:
        o["cookiesfrombrowser"] = ("firefox", PERFIL_FIREFOX) if PERFIL_FIREFOX else ("firefox",)
    return o


def baixar_audio(video_id):
    os.makedirs(PASTA_TEMP, exist_ok=True)
    base = os.path.join(PASTA_TEMP, video_id)
    o = opcoes_base_ytdlp()
    o.update({"format": "bestaudio[abr<=96]/worstaudio/bestaudio/best", "outtmpl": base + ".%(ext)s",
              "download_ranges": download_range_func(None, [(0, DURACAO_MAXIMA_S)]),
              "postprocessors": [{"key": "FFmpegExtractAudio", "preferredcodec": "wav", "preferredquality": "192"}],
              "postprocessor_args": {"extractaudio": ["-ac", "1", "-ar", "22050"], "ffmpeg": ["-ac", "1", "-ar", "22050"]}})
    respeitar_intervalo()
    try:
        with yt_dlp.YoutubeDL(o) as ydl:
            info = ydl.extract_info(f"https://www.youtube.com/watch?v={video_id}", download=True)
    except Exception as e:
        if eh_erro_bloqueio(str(e)) or "ffmpeg" not in str(e).lower():
            raise
        limpar_temp(video_id)           # ffmpeg falhou no corte: tenta de novo sem recortar o trecho
        o.pop("download_ranges", None)
        o.pop("postprocessor_args", None)
        with yt_dlp.YoutubeDL(o) as ydl:
            info = ydl.extract_info(f"https://www.youtube.com/watch?v={video_id}", download=True)
    return base + ".wav", info.get("title", ""), info.get("uploader") or info.get("channel") or "", info.get("duration")


def limpar_temp(video_id):
    for a in glob.glob(os.path.join(PASTA_TEMP, f"{video_id}.*")):
        try:
            os.remove(a)
        except OSError:
            pass


def carregar_json(c, padrao):
    if os.path.exists(c):
        with open(c, "r", encoding="utf-8") as f:
            return json.load(f)
    return padrao


def salvar_json(c, d):
    with open(c + ".tmp", "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    for tentativa in range(8):          # OneDrive/antivírus podem travar o arquivo por instantes (WinError 5)
        try:
            os.replace(c + ".tmp", c)
            return
        except PermissionError:
            time.sleep(0.5 * (tentativa + 1))
    os.replace(c + ".tmp", c)



def caminho_lote(pasta, n, compacto=False):
    return os.path.join(pasta, "compacto" if compacto else "", f"lote_{n:03d}.json")


def carregar_tudo(pasta):
    """Lê todos os lotes já feitos. Retorna (dados {k: analise}, indice {k: n_lote})."""
    dados = {}
    indice = carregar_json(os.path.join(pasta, "indice.json"), {})
    for arq in sorted(glob.glob(os.path.join(pasta, "lote_*.json"))):
        dados.update(carregar_json(arq, {}))
    return dados, indice


def lote_para(k, indice):
    """Mantém a faixa sempre no mesmo lote; faixas novas vão para o último lote com vaga."""
    if k in indice:
        return indice[k]
    cont = {}
    for n in indice.values():
        cont[n] = cont.get(n, 0) + 1
    n = max(cont) if cont else 1
    if cont.get(n, 0) >= FAIXAS_POR_LOTE:
        n += 1
    indice[k] = n
    return n


def resumo_compacto(d):
    """Só o que o classificador precisa (~1 KB por faixa), para mandar rápido no chat."""
    r, t, e, h, di, v, ex = (d.get(x, {}) for x in ("ritmo", "textura", "espectro", "harmonia", "dinamica", "voz", "extra"))
    return {"nome": d.get("nome"), "video": d.get("video_usado"), "dur_s": d.get("duracao_video_s"),
            "bpm": r.get("bpm"), "bpm_alt": ex.get("bpm_alternativo"), "onsets_s": r.get("densidade_onsets_por_s"),
            "pulso": r.get("regularidade_pulso"), "perc": t.get("razao_percussivo"), "flat": t.get("flatness_media"),
            "centroide": e.get("centroide_hz_media"), "bandas": e.get("bandas"), "tom": h.get("tonalidade"),
            "modo": h.get("modo"), "conf_tom": h.get("confianca_tonalidade"), "rms": di.get("rms_media"),
            "dinamica_db": di.get("faixa_dinamica_db"), "tendencia": di.get("tendencia_energia"),
            "repeticao": di.get("indice_repeticao"), "lufs": ex.get("lufs"),
            "voz_panns": v.get("panns_max"), "voz_pct": v.get("trechos_com_voz_pct"),
            "voz_heur": (v.get("heuristica") or {}).get("energia_banda_vocal")}


def salvar_faixa(pasta, indice, k, analise, dados):
    os.makedirs(os.path.join(pasta, "compacto"), exist_ok=True)
    n = lote_para(k, indice)
    dados[k] = analise
    do_lote = {kk: v for kk, v in dados.items() if indice.get(kk) == n}
    salvar_json(caminho_lote(pasta, n), do_lote)
    salvar_json(caminho_lote(pasta, n, True), {kk: resumo_compacto(v) for kk, v in do_lote.items()})
    salvar_json(os.path.join(pasta, "indice.json"), indice)


def registra_falha(pasta, k, erro):
    """Guarda faixas que não baixaram (vídeo indisponível etc.); o gera_veredito.py usa isto."""
    c = os.path.join(pasta, "falhas.json")
    d = carregar_json(c, {})
    d[k] = {"erro": str(erro)[:300], "quando": time.strftime("%Y-%m-%d %H:%M")}
    salvar_json(c, d)


def selecionar_faixas(args):
    cat = carregar_json(args.catalogo, {})
    faixas = cat.get("faixas", [])
    ids = args.grupos.split(",") if args.grupos else (GRUPOS_OBRAS if args.so_obras else [])
    alvo = {g[2:] if g.startswith("t-") else g for g in ids}
    if alvo:
        faixas = [f for f in faixas if alvo & set(f.get("tm", []))]
    if getattr(args, "revisar", False):
        faixas = [f for f in faixas if "não conferida" in (f.get("aviso") or "")]
    if getattr(args, "lista", ""):
        ks = {l.strip() for l in open(args.lista, encoding="utf-8") if l.strip()}
        faixas = [f for f in faixas if f["k"] in ks]
    if alvo and not faixas:
        print("ATENÇÃO: nenhuma faixa desses grupos no catálogo. O seu musicas.json provavelmente é antigo (sem as trilhas de obras).")
        print("Baixe a versão atual: https://fabricio1974.github.io/OneShotPandora/musicrpg/catalogo/musicas.json")
    if args.limite:
        faixas = faixas[: args.limite]
    return faixas


_prog = {"total": 0, "feitas": 0, "falhas": 0, "inicio": time.time(), "ativos": {}, "lock": threading.Lock()}


def _marca(faixa, estado):
    with _prog["lock"]:
        _prog["ativos"][faixa["k"]] = (faixa.get("nome", faixa["k"]), estado)


def _desmarca(faixa):
    with _prog["lock"]:
        _prog["ativos"].pop(faixa["k"], None)


def _eta():
    f = _prog["feitas"] + _prog["falhas"]
    if not f:
        return "calculando..."
    resta = (time.time() - _prog["inicio"]) / f * (_prog["total"] - f)
    return f"~{int(resta // 60)} min restantes"


def _batimento():
    """A cada 20 s mostra o que está em andamento, para você saber que não travou."""
    while True:
        time.sleep(20)
        with _prog["lock"]:
            itens = list(_prog["ativos"].values())
        if itens:
            print(f"  ... em andamento ({_prog['feitas']}/{_prog['total']} prontas, {_eta()}): " +
                  " | ".join(f"{n[:45]} [{e}]" for n, e in itens), flush=True)


def baixar_uma(faixa):
    """Roda em thread. Retorna (faixa, wav, titulo, canal, duracao) ou (faixa, None, erro...)."""
    k, ultimo = faixa["k"], None
    _marca(faixa, "baixando")
    t0 = time.time()
    print(f"  [baixando] {faixa.get('nome', k)}", flush=True)
    for vid in [v for v in dict.fromkeys(faixa.get("videos", []) + [k]) if v]:
        while True:
            try:
                wav, t, c, d = baixar_audio(vid)
                _marca(faixa, "analisando")
                print(f"  [baixado em {time.time()-t0:.0f}s] ({formatar_tempo(d)}), analisando: {faixa.get('nome', k)}", flush=True)
                return faixa, vid, wav, t, c, d, None
            except Exception as e:
                msg = str(e)
                if eh_erro_bloqueio(msg):
                    if not tratar_bloqueio(msg, vid):
                        return faixa, vid, None, "", "", None, "INTERROMPIDO"
                    continue
                ultimo = msg
                limpar_temp(vid)
                break
    return faixa, None, None, "", "", None, ultimo or "sem vídeo válido"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalogo", default=ARQUIVO_CATALOGO)
    ap.add_argument("--saida", default=PASTA_SAIDA)
    ap.add_argument("--grupos", default="")
    ap.add_argument("--so-obras", action="store_true")
    ap.add_argument("--revisar", action="store_true", help="só as faixas marcadas 'não conferida de ouvido' (as adicionadas por curadoria sem escuta)")
    ap.add_argument("--lista", default="", help="arquivo .txt com um id (k) por linha para analisar só esses")
    ap.add_argument("--limite", type=int, default=0)
    ap.add_argument("--sem-voz", action="store_true", help="não usa o modelo de voz (não precisa do PANNs); a voz fica para depois")
    ap.add_argument("--duracao", type=int, default=DURACAO_MAXIMA_S, help="segundos analisados por faixa")
    ap.add_argument("--downloads", type=int, default=DOWNLOADS_SIMULTANEOS)
    ap.add_argument("--analises", type=int, default=ANALISES_SIMULTANEAS)
    args = ap.parse_args()
    os.environ['MRPG_SEMVOZ'] = '1' if args.sem_voz else '0'
    os.environ['MRPG_DUR'] = str(args.duracao)   # os processos filhos herdam
    globals()['DURACAO_MAXIMA_S'] = args.duracao

    import importlib.util
    modelo_thr = None
    if not args.sem_voz and importlib.util.find_spec("panns_inference"):   # só verifica se existe; NÃO importa (o import já exige os arquivos)
        if not modelo_disponivel():
            print("Modelo de voz ainda não está pronto: baixando em segundo plano enquanto as faixas são analisadas.", flush=True)
            modelo_thr = baixar_modelo_em_segundo_plano()
    elif not args.sem_voz:
        os.environ["MRPG_SEMVOZ"] = "1"
        print("panns-inference não instalado: análise sem voz.", flush=True)
    faixas = selecionar_faixas(args)
    os.makedirs(args.saida, exist_ok=True)
    dados, indice = carregar_tudo(args.saida)
    pend = [f for f in faixas if f["k"] not in dados]
    voz_pend = [k for k, v in dados.items() if (v.get("voz") or {}).get("pendente")]
    print(f"{len(faixas)} faixas selecionadas, {len(pend)} pendentes | downloads {args.downloads} | análises {args.analises}")
    if not pend and not voz_pend:
        return
    ok = 0
    _prog["total"] = len(pend)
    threading.Thread(target=_batimento, daemon=True).start()
    falhas = []
    futuros = {}
    parar = False
    with ProcessPoolExecutor(max_workers=args.analises) as proc, ThreadPoolExecutor(max_workers=args.downloads) as thr:
        baixando = {thr.submit(baixar_uma, f) for f in pend[: args.downloads * 2]}
        fila = iter(pend[args.downloads * 2:])
        while baixando or futuros:
            pronto, _ = wait(list(baixando) + list(futuros), return_when=FIRST_COMPLETED)
            for fut in pronto:
                if fut in baixando:
                    baixando.discard(fut)
                    faixa, vid, wav, t, c, d, erro = fut.result()
                    if erro == "INTERROMPIDO":
                        parar = True
                    elif wav:
                        futuros[proc.submit(analisar_audio_completo, wav)] = (faixa, vid, t, c, d)
                    else:
                        falhas.append((faixa["k"], erro))
                        _prog["falhas"] += 1
                        registra_falha(args.saida, faixa["k"], erro)
                        _desmarca(faixa)
                        print(f"  [ERRO DOWNLOAD] {faixa.get('nome')}: {erro}")
                    if not parar:
                        nxt = next(fila, None)
                        if nxt:
                            baixando.add(thr.submit(baixar_uma, nxt))
                else:
                    faixa, vid, t, c, d = futuros.pop(fut)
                    try:
                        analise = {"nome": faixa.get("nome"), "video_usado": vid, "titulo_youtube": t,
                                   "canal_youtube": c, "duracao_video_s": d, **fut.result()}
                        salvar_faixa(args.saida, indice, faixa["k"], analise, dados)
                        ok += 1
                        _prog["feitas"] = ok
                        _desmarca(faixa)
                        v = dados[faixa["k"]]["voz"]
                        print(f"  [OK {ok}/{len(pend)}] {faixa.get('nome')} | voz={v.get('provavel_voz')} panns={v.get('panns_max')} | {_eta()}", flush=True)
                    except Exception as e:
                        falhas.append((faixa["k"], str(e)))
                        _prog["falhas"] += 1
                        _desmarca(faixa)
                        print(f"  [ERRO ANÁLISE] {faixa.get('nome')}: {e}")
                    finally:
                        limpar_temp(vid)
            if parar and not baixando and not futuros:
                break
    # 2ª etapa: voz das faixas analisadas antes de o modelo ficar pronto
    pendentes_voz = [k for k, v in dados.items() if (v.get("voz") or {}).get("pendente")]
    if pendentes_voz and os.environ.get("MRPG_SEMVOZ") != "1":
        print(f"\n2ª etapa: voz de {len(pendentes_voz)} faixa(s). Aguardando o modelo terminar de baixar...", flush=True)
        while not modelo_disponivel() and modelo_thr is not None and modelo_thr.is_alive():
            time.sleep(10)
        if modelo_disponivel():
            with ProcessPoolExecutor(max_workers=max(1, args.analises // 2)) as proc2:
                futs = {}
                for k in pendentes_voz:
                    wav = os.path.join(PASTA_VOZ, f"{dados[k].get('video_usado')}.wav")
                    if os.path.exists(wav):
                        futs[proc2.submit(so_voz, wav)] = (k, wav)
                feitas = 0
                for fut in list(futs):
                    k, wav = futs[fut]
                    try:
                        dados[k]["voz"] = fut.result()
                        salvar_faixa(args.saida, indice, k, dados[k], dados)
                        os.remove(wav)
                        feitas += 1
                        print(f"  [voz {feitas}/{len(futs)}] {dados[k].get('nome')} | panns={dados[k]['voz'].get('panns_max')}", flush=True)
                    except Exception as e:
                        print(f"  [ERRO voz] {k}: {e}")
        else:
            print("O modelo de voz não terminou de baixar. Rode de novo mais tarde (ele retoma de onde parou).")
    print(f"\nFim: {ok} analisadas, {len(falhas)} falhas. Total na pasta '{args.saida}': {len(dados)}")
    for k, e in falhas:
        print(f"  - {k}: {e}")


if __name__ == "__main__":
    main()
