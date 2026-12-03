#!/usr/bin/env python3
"""Combate 2: tools/curadoria/combate2_*.json -> musicas.json (md 'c'; grupos por obra/regiao/estilo na visao Tematica). Idempotente."""
import json, glob, pathlib, re, unicodedata, hashlib
RAIZ = pathlib.Path(__file__).resolve().parent
R = RAIZ.parent / 'musicrpg' / 'catalogo'
m = json.load(open(R/'musicas.json', encoding='utf-8'))
amb = json.load(open(R/'ambientes.json', encoding='utf-8'))
existentes = {f['k'] for f in m['faixas']} | {v for f in m['faixas'] for v in f.get('videos', [])}
CENAS = {g['id'][2:] for c in m['vistas']['cena'] for g in c['grupos']}
EMS = {g['id'][2:] for c in m['vistas']['emocao'] for g in c['grupos']}
EMMAP = {'furia': 'tensao', 'medo': 'tensao', 'misterio': 'tensao', 'epico': 'solenidade'}
CATS = {'obra': ('tc-cb-obras', 'Combate · Obras', 'Jogos, animes, filmes e séries', 350),
        'regiao': ('tc-cb-regioes', 'Combate · Regiões e países', 'Tambores e batalhas de cada tradição', 20),
        'geral': ('tc-cb-geral', 'Combate · Estilos gerais', 'Orquestral, clássica, metal e eletrônica sombria', 280)}
def slug(t): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode()).strip('-')[:24] or 'x'
ID = re.compile(r'^[A-Za-z0-9_-]{11}$')
novos = []; rej = 0
for arq in sorted(glob.glob(str(RAIZ/'curadoria'/'combate[23]_*.json'))):
    for x in json.load(open(arq, encoding='utf-8')):
        i = x.get('id', '')
        if not ID.match(i) or i in existentes: rej += 1; continue
        existentes.add(i); novos.append(x)
tema = m['vistas']['tema']
for origem, (cid, nome, sub, hue) in CATS.items():
    if not any(c['id'] == cid for c in tema):
        tema.insert(0, {'id': cid, 'nome': nome, 'sub': sub, 'hue': hue, 'grupos': []})
catd = {c['id']: c for c in tema}
for x in novos:
    cena = x.get('cena') if x.get('cena') in CENAS else 'RGM'
    em = EMMAP.get(x.get('em'), x.get('em')); em = em if em in EMS else 'tensao'
    gnome = (x.get('grupo') or 'Outros').strip(); gs = slug(gnome); origem = x.get('origem') if x.get('origem') in CATS else 'geral'
    m['faixas'].append({'k': x['id'], 'nome': x['nome'], 'momento': x.get('nota', ''), 'videos': [x['id']], 'cena': cena, 'tm': [gs], 'voc': int(x.get('voc', 0)), 'em': em, 'md': 'c', 'aviso': 'não conferida de ouvido; duração e canal não verificados'})
    cat = catd[CATS[origem][0]]; gid = 'cb-' + origem[0] + '-' + gs
    g = next((g for g in cat['grupos'] if g['id'] == gid), None)
    if not g:
        g = {'id': gid, 'nome': gnome, 'sub': '', 'tags': [], 'hue': int(hashlib.md5(gnome.encode()).hexdigest()[:4], 16) % 360, 'keys': []}; cat['grupos'].append(g)
    g['keys'].append(x['id'])
    for vis, pref, val in (('cena', 'c-', cena), ('emocao', 'e-', em)):
        for c in m['vistas'][vis]:
            for gg in c['grupos']:
                if gg['id'] == pref + val and x['id'] not in gg['keys']: gg['keys'].append(x['id'])
for cat in tema:
    if cat['id'] in {v[0] for v in CATS.values()}: cat['grupos'].sort(key=lambda g: g['nome'].lower())
m['versao'] = m.get('versao', 0) + 1 if novos else m.get('versao', 0)
json.dump(m, open(R/'musicas.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('combate2: novas', len(novos), 'rejeitadas', rej, 'versao', m['versao'])
