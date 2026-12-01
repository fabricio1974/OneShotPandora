#!/usr/bin/env python3
"""Baixa pacotes de efeitos sonoros (OpenGameArt e Kenney) conferindo a licença de cada um.

Só usa a biblioteca padrão do Python. Rode no seu PC (o ambiente do Claude não alcança esses sites):

    python baixar_packs.py                 # baixa tudo da lista abaixo para ./packs/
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
    # slug, página, aceita OGA-BY, observação
    ('spell-sounds',       'https://opengameart.org/content/spell-sounds',            True,  'Magia (várias) - Augmentality'),
    ('80-cc0-rpg-sfx',     'https://opengameart.org/content/80-cc0-rpg-sfx',          False, 'Magia (várias) - rubberduck'),
    ('25-cc0-bang-firework', 'https://opengameart.org/content/25-cc0-bang-firework-sfx', False, 'Explosões'),
    ('80-cc0-creature-sfx', 'https://opengameart.org/content/80-cc0-creature-sfx',    False, 'Rugidos e criaturas - rubberduck'),
    ('100-cc0-sfx',        'https://opengameart.org/content/100-cc0-sfx',             False, 'Vidro, pratos, sinos, mola/batida - rubberduck'),
    ('kenney_rpg-audio',   'https://kenney.nl/assets/rpg-audio',                      False, 'Foley RPG - Kenney'),
    ('kenney_impact-sounds', 'https://kenney.nl/assets/impact-sounds',                False, 'Impactos - Kenney'),
]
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
    ap = argparse.ArgumentParser(); ap.add_argument('--saida', default='packs'); ap.add_argument('--so', default=''); ap.add_argument('--forcar', default='', help='slug de um pacote cuja licença você mesmo conferiu na página (baixa mesmo assim)')
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True)
    rel = {}
    for slug, url, oga_by, obs in PACOTES:
        if a.so and a.so not in slug: continue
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


if __name__ == '__main__':
    main()
