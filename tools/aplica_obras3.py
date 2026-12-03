#!/usr/bin/env python3
"""obras3_*.json (rodadas de pesquisa) -> musicas.json nos grupos de obras unificados. Idempotente."""
import json, glob, pathlib, re, unicodedata, hashlib
RAIZ = pathlib.Path(__file__).resolve().parent; R = RAIZ.parent/'musicrpg'/'catalogo'
m = json.load(open(R/'musicas.json', encoding='utf-8')); tema = m['vistas']['tema']
ex = {f['k'] for f in m['faixas']} | {v for f in m['faixas'] for v in f.get('videos', [])}
CENAS = {g['id'][2:] for c in m['vistas']['cena'] for g in c['grupos']}; EMS = {g['id'][2:] for c in m['vistas']['emocao'] for g in c['grupos']}
EMMAP = {'furia': 'tensao', 'medo': 'tensao', 'misterio': 'tensao', 'epico': 'solenidade'}
CAT = {'j': 'tc-ob-jogos', 'a': 'tc-ob-animes', 'f': 'tc-ob-filmes'}
def norm(t): return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]+', ' ', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode())).strip()
def slug(t): return re.sub(r'\s+', '-', norm(t))[:30]
ID = re.compile(r'^[A-Za-z0-9_-]{11}$'); novos = []; rej = 0
for arq in sorted(glob.glob(str(RAIZ/'curadoria'/'obras3_*.json'))):
    for x in json.load(open(arq, encoding='utf-8')):
        i = x.get('id', '')
        if not ID.match(i) or i in ex or x.get('tipo') not in CAT or not x.get('grupo'): rej += 1; continue
        ex.add(i); novos.append(x)
cats = {c['id']: c for c in tema}
for x in novos:
    md = 'c' if x.get('md') == 'c' else 'p'
    cena = x.get('cena') if x.get('cena') in CENAS else ('RGM' if md == 'c' else 'LMM')
    em = EMMAP.get(x.get('em'), x.get('em')); em = em if em in EMS else ('tensao' if md == 'c' else 'calma')
    cat = cats[CAT[x['tipo']]]; alvo = norm(x['grupo'])
    g = next((g for g in cat['grupos'] if norm(g['nome']) == alvo), None) or next((g for c in cats.values() if c['id'] in CAT.values() for g in c['grupos'] if norm(g['nome']) == alvo), None)
    if not g:
        g = {'id': 'o-' + slug(x['grupo']), 'nome': x['grupo'], 'sub': '', 'tags': [], 'hue': int(hashlib.md5(x['grupo'].encode()).hexdigest()[:4], 16) % 360, 'keys': []}; cat['grupos'].append(g)
    m['faixas'].append({'k': x['id'], 'nome': x['nome'], 'momento': x.get('nota', ''), 'videos': [x['id']], 'cena': cena, 'tm': [g['id'][2:] if g['id'].startswith(('o-', 't-')) else g['id']], 'voc': int(x.get('voc', 0)), 'em': em, 'md': md, 'aviso': 'não conferida de ouvido; duração e canal não verificados'})
    if x['id'] not in g['keys']: g['keys'].append(x['id'])
    for vis, pref, val in (('cena', 'c-', cena), ('emocao', 'e-', em)):
        for c in m['vistas'][vis]:
            for gg in c['grupos']:
                if gg['id'] == pref + val and x['id'] not in gg['keys']: gg['keys'].append(x['id'])
for c in cats.values():
    if c['id'] in CAT.values(): c['grupos'].sort(key=lambda g: g['nome'].lower())
if novos: m['versao'] = m.get('versao', 0) + 1
json.dump(m, open(R/'musicas.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
rel = sorted((len(g['keys']), g['nome']) for c in cats.values() if c['id'] in CAT.values() for g in c['grupos'])
print('obras3: novas', len(novos), 'rejeitadas', rej, '| obras >=20:', sum(1 for r in rel if r[0] >= 20), 'de', len(rel))
json.dump([[n, nm] for n, nm in rel], open('/tmp/cat_info/obras_cont.json', 'w'), ensure_ascii=False)
