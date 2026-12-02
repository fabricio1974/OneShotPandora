#!/usr/bin/env python3
"""Transforma as medidas do analisar_obras.py em vereditos para o catálogo do Music RPG.

Uso (na pasta onde estão musicas.json e analise_acustica/):
    python gera_veredito.py                      -> escreve ver_r4_C.json e para_ouvir.md
    python gera_veredito.py --catalogo musicas.json --analise analise_acustica

REGRAS (conservadoras; o programa NÃO ouve música, só mede):
  remover  : vídeo indisponível/não baixou; voz forte (PANNs >= 0.70 em >= 40% dos trechos); duração do vídeo > 20 min
             (álbum/compilação) ou < 25 s (trecho curto demais) em faixa que não é de ambiente.
  ajustar  : voz moderada (PANNs 0.40–0.70) -> marca voc=1 (some do filtro "só instrumental"); faixa 'c' (combate) com
             medidas claramente calmas -> md='p'; faixa 'p' com medidas claramente de combate NÃO é alterada (vai para ouvir).
  ok       : o resto, MAS só significa "as medidas não contradizem o catálogo".
  para_ouvir.md: título do YouTube pouco parecido com o nome do catálogo, voz entre 0.25 e 0.40, medidas ambíguas.
Depois: copie ver_r4_C.json para tools/curadoria/ e rode aplica_revisao_r4.py (ou me mande o arquivo)."""
import json, sys, re, argparse, pathlib, glob, unicodedata

def norm(t):
    t = unicodedata.normalize('NFKD', t or '').encode('ascii', 'ignore').decode().lower()
    return set(w for w in re.findall(r'[a-z0-9]{3,}', t) if w not in {'the', 'and', 'ost', 'theme', 'music', 'official', 'topic', 'from', 'with', 'game', 'soundtrack'})

def carrega(pasta):
    d = {}
    for a in sorted(glob.glob(str(pathlib.Path(pasta) / 'lote_*.json'))):
        d.update(json.load(open(a, encoding='utf-8')))
    return d

ap = argparse.ArgumentParser()
ap.add_argument('--catalogo', default='musicas.json')
ap.add_argument('--analise', default='analise_acustica')
ap.add_argument('--saida', default='ver_r4_C.json')
a = ap.parse_args()
cat = {f['k']: f for f in json.load(open(a.catalogo, encoding='utf-8'))['faixas']}
dados = carrega(a.analise)
fp = pathlib.Path(a.analise) / 'falhas.json'
falhas = json.load(open(fp, encoding='utf-8')) if fp.exists() else {}
ver, ouvir = [], []
for k, d in dados.items():
    f = cat.get(k)
    if not f: continue
    v = d.get('voz') or {}
    p, pct = v.get('panns_max'), v.get('trechos_com_voz_pct') or 0
    dur = d.get('duracao_video_s')
    amb = 'ambiente' in (f.get('nome', '') + ' '.join(f.get('tm', []))).lower()
    r = (d.get('ritmo') or {}); en = (d.get('dinamica') or {})
    motivo = []; veredito = 'ok'; extra = {}
    if p is not None and p >= 0.70 and pct >= 40:
        veredito = 'remover'; motivo.append(f'voz forte (PANNs {p}, {pct}% dos trechos)')
    elif dur and not amb and (dur > 1200 or dur < 25):
        veredito = 'remover'; motivo.append(f'duração do vídeo {int(dur)} s ({"álbum/compilação" if dur > 1200 else "curto demais"})')
    elif p is not None and p >= 0.40:
        veredito = 'ajustar'; extra['voc'] = 1; motivo.append(f'voz moderada (PANNs {p}); marcada voc=1')
    if veredito != 'remover' and f.get('md') == 'c':
        ons, rms = r.get('densidade_onsets_por_s'), en.get('rms_media')
        if ons is not None and rms is not None and ons < 1.0 and rms < 0.04:
            veredito = 'ajustar'; extra['md'] = 'p'; motivo.append(f'medidas calmas (ataques {ons}/s, RMS {rms}); combate -> tranquila')
    sim = len(norm(f['nome']) & norm(d.get('titulo_youtube', ''))) / max(1, len(norm(f['nome'])))
    if veredito == 'ok' and (sim < 0.25 or (p is not None and 0.25 <= p < 0.40)):
        ouvir.append((k, f['nome'], d.get('titulo_youtube', ''), d.get('canal_youtube', ''), dur, p, round(sim, 2)))
    if sim < 0.25: motivo.append(f'título do YouTube pouco parecido: "{d.get("titulo_youtube","")}"')
    item = {'id': k, 'veredito': veredito, 'motivo': '; '.join(motivo) or 'medidas não contradizem o catálogo (não é confirmação de escuta)',
            'canal': d.get('canal_youtube', ''), 'duracao_s': int(dur) if dur else 0, 'voz_panns': p}
    item.update(extra); ver.append(item)
for k, x in falhas.items():
    if k in cat and k not in dados:
        ver.append({'id': k, 'veredito': 'remover', 'motivo': 'não foi possível baixar: ' + x.get('erro', '')[:120]})
json.dump(ver, open(a.saida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open('para_ouvir.md', 'w', encoding='utf-8') as o:
    o.write('# Faixas para ouvir de verdade\n\nAs medidas não bastam nestes casos.\n\n')
    for k, n, t, c, dur, p, sim in ouvir:
        o.write(f'- **{n}** (`{k}`) — YouTube: "{t}" / {c} / {int(dur or 0)} s / voz {p} / parecença do título {sim}\n')
import collections
print(dict(collections.Counter(x['veredito'] for x in ver)), '| para ouvir:', len(ouvir), '|', a.saida)
