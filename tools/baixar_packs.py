#!/usr/bin/env python3
"""Baixa pacotes de efeitos sonoros (OpenGameArt e Kenney) conferindo a licença de cada um.

Só usa a biblioteca padrão do Python. Rode no seu PC (o ambiente do Claude não alcança esses sites):

    python baixar_packs.py                 # baixa tudo da lista abaixo para ./packs/ (e gera packs/sfx_packs.zip)
    python baixar_packs.py --so spell      # só os pacotes cujo nome contém "spell"
    python baixar_packs.py --saida D:\\packs

O que ele faz para cada página:
  1. abre a página do pacote e lê o campo de licença;
  2. aceita CC0 (e OGA-BY 3.0 só nos pacotes marcados, pois exige crédito, que o site já mostra);
  3. se a licença estiver em branco ou for outra, NÃO baixa e diz o motivo em packs/_relatorio.json;
  4. baixa os .zip (ou arquivos de áudio soltos) e extrai só os áudios (.ogg .wav .mp3 .flac).
"""
import argparse, html, json, os, re, sys, time, urllib.parse, urllib.request, zipfile

PACOTES = [
    # slug, página, aceita OGA-BY, observação, aceita licença em branco se o texto da página disser CC0 (fica marcado "conferir")
    ('spell-sounds',       'https://opengameart.org/content/spell-sounds',            True,  'Magia (várias) - Augmentality', False),
    ('80-cc0-rpg-sfx',     'https://opengameart.org/content/80-cc0-rpg-sfx',          False, 'Magia (várias) - rubberduck', False),
    ('25-cc0-bang-firework', 'https://opengameart.org/content/25-cc0-bang-firework-sfx', False, 'Explosões', True),
    ('80-cc0-creature-sfx', 'https://opengameart.org/content/80-cc0-creature-sfx',    False, 'Rugidos e criaturas - rubberduck', False),
    ('100-cc0-sfx',        'https://opengameart.org/content/100-cc0-sfx',             False, 'Vidro, pratos, sinos, mola/batida, portas - rubberduck', False),
    ('door-open-door-close-set', 'https://opengameart.org/content/door-open-door-close-set', False, 'Portas - qubodup', False),
    ('door-lock-sounds',   'https://opengameart.org/content/door-lock-sounds',        False, 'Chave na fechadura - Cough-E', False),
    ('medieval-weapon-impacts', 'https://opengameart.org/content/medieval-sound-effects-weapon-impacts', False, 'Impactos de armas medievais - StillNorthMedia', True),
    ('steps-wood-stone-leaves-gravel-mud', 'https://opengameart.org/content/different-steps-on-wood-stone-leaves-gravel-and-mud', False, 'Passos - página costuma bloquear robôs (baixe à mão se falhar)', True),
    ('kenney_rpg-audio',   'https://kenney.nl/assets/rpg-audio',                      False, 'Foley RPG - Kenney', False),
    ('kenney_impact-sounds', 'https://kenney.nl/assets/impact-sounds',                False, 'Impactos - Kenney', False),
    # --- lote 2: clima, água, fogo, arco/besta, mortos-vivos (endereços vistos em buscas; o script confere a licença de cada um) ---
    ('rain-long-thunder',  'https://opengameart.org/content/rain-long-thunder',       False, 'Chuva e trovão longo - WuxiaScrub', False),
    ('rain-loopable',      'https://opengameart.org/content/rain-loopable',           False, 'Chuva em loop', False),
    ('rain-on-window-loop', 'https://opengameart.org/content/rain-on-window-loop',    False, 'Chuva na janela (a página tem várias licenças; só baixa se constar CC0)', False),
    ('40-cc0-water-splash-slime', 'https://opengameart.org/content/40-cc0-water-splash-slime-sfx', False, 'Água, respingos, bolhas, gosma - rubberduck', False),
    ('75-cc0-breaking-falling-hit', 'https://opengameart.org/content/75-cc0-breaking-falling-hit-sfx', False, 'Quebrar, cair, desabar - rubberduck', False),
    ('30-cc0-sfx-loops',   'https://opengameart.org/content/30-cc0-sfx-loops',        False, 'Loops (água, chuva, alarme) - rubberduck', False),
    ('100-cc0-metal-and-wood', 'https://opengameart.org/content/100-cc0-metal-and-wood-sfx', False, 'Metal e madeira (martelo, chaves, portas) - rubberduck', False),
    ('fireplace-sound-loop', 'https://opengameart.org/content/fireplace-sound-loop',  False, 'Lareira em loop - PagDev (arquivo de 10 MB)', False),
    ('fire-crackling',     'https://opengameart.org/content/fire-crackling',          False, 'Fogo crepitando - AntumDeluge', False),
    ('fire-staff-sound-effects', 'https://opengameart.org/content/fire-staff-sound-effects', False, 'Cajado de fogo - LEGIT Audio (zip de 29 MB)', False),
    ('wind',               'https://opengameart.org/content/wind',                    False, 'Vento - IgnasD', False),
    ('wind1',              'https://opengameart.org/content/wind1',                   False, 'Vento (5 loops de 1 min) - Luke.RUSTLTD', False),
    ('wind-whoosh-loop',   'https://opengameart.org/content/wind-whoosh-loop',        False, 'Vento assobiando - SketchMan3', False),
    ('short-wind-sound',   'https://opengameart.org/content/short-wind-sound',        False, 'Rajada curta - remaxim', False),
    ('medieval-weapon-textures', 'https://opengameart.org/content/medieval-sound-effects-weapon-textures', False, 'Arco, besta, flecha, sacar arma - StillNorthMedia', True),
    ('zombies-sound-pack', 'https://opengameart.org/content/zombies-sound-pack',      False, 'Zumbis (24 sons) - artisticdude', False),
]
# NÃO incluídos de propósito (licença não é CC0): "Thunder, rain and wind" (GPL), "Thunder" (CC-BY 3.0), "Thunder / Lightning Ambience" (CC-BY 4.0),
# "Undead Sound effects" (CC-BY 4.0), "Crossbow sounds" (CC-BY/GPL). Se quiser algum, confira a licença e passe --forcar <slug>.
# pacotes que já estão no site (nome da pasta/zip que o processa_efeitos.py usa): não baixa de novo
JA_NO_SITE = {'kenney_rpg-audio', 'kenney_impact-sounds'}
AUDIO = re.compile(r'\.(ogg|wav|mp3|flac)$', re.I)
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) MusicRPG-baixador/1.0 (uso pessoal; confere licenca)'}


def pega(url, binario=False):
    for tentativa in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                dados = r.read()
            return dados if binario else dados.decode('utf-8', 'replace')
        except Exception as e:
            if tentativa == 2: raise
            time.sleep(2 * (tentativa + 1))


def licenca(pagina):
    """Devolve (rotulo, texto_bruto) lendo o bloco de licença da página."""
    m = re.search(r'field-name-field-art-licenses.*?</div>\s*</div>', pagina, re.S | re.I)
    bloco = html.unescape(re.sub(r'<[^>]+>', ' ', m.group(0))) if m else ''
    bloco = re.sub(r'\s+', ' ', bloco).strip()
    if re.search(r'CC0|publicdomain/zero', (m.group(0) if m else ''), re.I): return 'CC0', bloco
    if re.search(r'OGA-BY', bloco, re.I): return 'OGA-BY', bloco
    if not m:   # Kenney não usa esse campo: procura o texto na página inteira
        if re.search(r'Creative Commons CC0|publicdomain/zero', pagina, re.I): return 'CC0', 'texto da página (Kenney)'
    return ('branco' if not bloco else 'outra'), bloco


def links_arquivos(pagina, base):
    achados = []
    for h in re.findall(r'href="([^"]+)"', pagina):
        h = html.unescape(h)
        if re.search(r'\.(zip|ogg|wav|mp3|flac)(\?|$)', h, re.I) and ('/sites/default/files/' in h or '/media/' in h or 'kenney' in h):
            u = urllib.parse.urljoin(base, h)
            if u not in achados: achados.append(u)
    return achados


def extrai(zbytes, destino):
    n = 0
    tmp = destino + '.tmp.zip'
    open(tmp, 'wb').write(zbytes)
    with zipfile.ZipFile(tmp) as z:
        for info in z.infolist():
            nome = info.filename.replace('\\', '/')
            if info.is_dir() or not AUDIO.search(nome) or '__MACOSX' in nome: continue
            alvo = os.path.normpath(os.path.join(destino, nome))
            if not alvo.startswith(os.path.abspath(destino) + os.sep) and not os.path.abspath(alvo).startswith(os.path.abspath(destino) + os.sep):
                continue   # proteção contra caminhos maliciosos no zip
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            with z.open(info) as o, open(alvo, 'wb') as f: f.write(o.read())
            n += 1
    os.remove(tmp)
    return n


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--saida', default='packs'); ap.add_argument('--so', default=''); ap.add_argument('--refazer', action='store_true', help='baixa de novo mesmo os já baixados'); ap.add_argument('--forcar', default='', help='slug de um pacote cuja licença você mesmo conferiu na página (baixa mesmo assim)')
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True)
    rel = {}
    for slug, url, oga_by, obs, texto_ok in PACOTES:
        if a.so and a.so not in slug: continue
        if slug in JA_NO_SITE and not a.refazer:
            print(f'\n== {slug}: já está no site (use --refazer para baixar de novo)'); continue
        if os.path.isdir(os.path.join(a.saida, slug)) and any(AUDIO.search(f) for _, _, fs in os.walk(os.path.join(a.saida, slug)) for f in fs) and not a.refazer:
            print(f'\n== {slug}: já baixado em {a.saida}'); continue
        print(f'\n== {slug}  ({obs})')
        r = {'pagina': url, 'status': '', 'arquivos': 0}
        rel[slug] = r
        try:
            pagina = pega(url)
        except Exception as e:
            r['status'] = f'erro ao abrir a página: {e}'; print('  ', r['status']); continue
        rot, bruto = licenca(pagina); r['licenca'] = rot; r['licenca_texto'] = bruto[:300]
        print('   licença lida:', rot, '|', bruto[:120])
        if a.forcar and a.forcar == slug: print('   --forcar: licença conferida por você')
        elif rot == 'branco' and texto_ok and re.search(r'CC0|public domain|no rights reserved', pagina, re.I):
            r['conferir'] = True; print('   licença em branco, mas o texto da página cita CC0: baixando e marcando para você conferir')
        elif not (rot == 'CC0' or (oga_by and rot == 'OGA-BY')):
            r['status'] = 'NÃO BAIXADO: licença não é CC0 (ou está em branco). Confira na página.'; print('  ', r['status']); continue
        links = links_arquivos(pagina, url)
        if not links:
            r['status'] = 'NÃO BAIXADO: nenhum link de arquivo achado na página (o site pode ter mudado).'; print('  ', r['status']); continue
        destino = os.path.join(a.saida, slug); os.makedirs(destino, exist_ok=True)
        for u in links:
            nome = os.path.basename(urllib.parse.urlparse(u).path)
            try:
                dados = pega(u, binario=True)
                if nome.lower().endswith('.zip'): r['arquivos'] += extrai(dados, destino)
                elif AUDIO.search(nome): open(os.path.join(destino, nome), 'wb').write(dados); r['arquivos'] += 1
                print(f'   ok {nome} ({len(dados)/1e6:.1f} MB)')
            except Exception as e:
                print(f'   falhou {nome}: {e}')
        r['status'] = 'baixado' if r['arquivos'] else 'NÃO BAIXADO: nenhum áudio extraído'
        r['url_arquivos'] = links
        open(os.path.join(destino, 'LICENCA.txt'), 'w', encoding='utf-8').write(f'{slug}\n{url}\nLicença lida na página: {rot} - {bruto}\n')
        print('  ', r['status'], r['arquivos'], 'áudios')
    json.dump(rel, open(os.path.join(a.saida, '_relatorio.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('\nRelatório em', os.path.join(a.saida, '_relatorio.json'))
    # um único zip com tudo, para entregar ao Claude (ele processa e põe no site)
    zp = os.path.join(os.path.abspath(a.saida), 'sfx_packs.zip'); n = 0
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
        for raiz, _, fs in os.walk(a.saida):
            for f in fs:
                if f == 'sfx_packs.zip': continue
                p = os.path.join(raiz, f)
                if AUDIO.search(f) or f in ('LICENCA.txt', '_relatorio.json'): z.write(p, os.path.relpath(p, a.saida)); n += 1
    print(f'Zip para entregar: {zp} ({n} arquivos)')


if __name__ == '__main__':
    main()
