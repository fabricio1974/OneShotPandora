#!/usr/bin/env python3
"""Trilhas de obras (animes etc.): tools/curadoria/obra_r*_*.json + obras_plano.json + revo_*.json -> musicas.json. Idempotente."""
import json, glob, pathlib
RAIZ = pathlib.Path(__file__).resolve().parent
R = RAIZ.parent / 'musicrpg' / 'catalogo'
plano = json.load(open(RAIZ/'curadoria'/'obras_plano.json', encoding='utf-8'))
G = {g['id']: g for g in plano['grupos']}
m = json.load(open(R/'musicas.json', encoding='utf-8'))
existentes = {f['k'] for f in m['faixas']}
por = {}
for arq in sorted(glob.glob(str(RAIZ/'curadoria'/'obra_r*_*.json'))):
    for x in json.load(open(arq, encoding='utf-8')):
        por.setdefault(x['grupo'], []).append(x)
REM = set(); AJ = {}
for arq in sorted(glob.glob(str(RAIZ/'curadoria'/'revo_*.json'))):
    for it in json.load(open(arq, encoding='utf-8')).get('itens', []):
        if it['veredito'] == 'remover': REM.add(it['id'])
        elif it['veredito'] == 'ajustar': AJ[it['id']] = it
for gid in list(por):
    novo = []
    for x in por[gid]:
        if x['id'] in REM: continue
        a = AJ.get(x['id'])
        if a:
            for c in ('voc', 'em', 'md', 'cena', 'nome'):
                if a.get(c) is not None: x[c] = a[c]
        novo.append(x)
    por[gid] = novo
for gid, itens in por.items():
    for x in itens:
        i = x['id']
        if i in existentes: continue
        existentes.add(i)
        m['faixas'].append({'k': i, 'nome': x['nome'], 'momento': x.get('nota', ''), 'videos': [i], 'cena': x.get('cena', 'LMF'),
                            'tm': [gid[2:]], 'voc': int(x.get('voc', 0)), 'em': x.get('em', 'calma'), 'md': x.get('md', 'p'),
                            'aviso': 'não conferida de ouvido'})
tema = m['vistas']['tema']
cat = next((c for c in tema if c['id'] == plano['categoria']['id']), None)
if not cat:
    cat = dict(plano['categoria']); cat['grupos'] = []; tema.insert(0, cat)
ach = {g['id']: g for g in cat['grupos']}
for gid, itens in por.items():
    meta = G[gid]
    g = ach.get(gid)
    if not g:
        g = {'id': gid, 'nome': meta['nome'], 'sub': meta['sub'], 'tags': [], 'hue': meta['hue'], 'keys': []}
        cat['grupos'].append(g)
    g['keys'] += [x['id'] for x in itens if x['id'] not in g['keys']]
tem = {x['id']: x for l in por.values() for x in l}
for vis, pref, campo in (('cena', 'c-', 'cena'), ('emocao', 'e-', 'em')):
    for c in m['vistas'][vis]:
        for g in c['grupos']:
            for i, x in tem.items():
                if g['id'] == pref + str(x.get(campo)) and i not in g['keys']:
                    g['keys'].append(i)
json.dump(m, open(R/'musicas.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('obras: faixas', len(tem), 'grupos', len(por))
