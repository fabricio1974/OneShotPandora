#!/usr/bin/env python3
"""Acrescenta músicas por cultura (tools/curadoria/cult_r*_*.json) ao musicas.json, usando o plano
tools/curadoria/culturas_plano.json para categorias e grupos. Idempotente. Roda depois de aplica_criaturas.py."""
import json, glob, pathlib
RAIZ = pathlib.Path(__file__).resolve().parent
R = RAIZ.parent / 'musicrpg' / 'catalogo'
plano = json.load(open(RAIZ/'curadoria'/'culturas_plano.json', encoding='utf-8'))
G = {g['id']: g for g in plano['grupos']}
m = json.load(open(R/'musicas.json', encoding='utf-8'))
existentes = {f['k'] for f in m['faixas']}
por = {}
for arq in sorted(glob.glob(str(RAIZ/'curadoria'/'cult_r*_*.json'))):
    d = json.load(open(arq, encoding='utf-8'))
    for x in (d if isinstance(d, list) else d.get('faixas', [])):
        por.setdefault(x['grupo'], []).append(x)
# revisões adversariais (rev*_*.json): remover / ajustar / trocar_link
REM = set(); AJ = {}; TROCA = {}
NOME_NOVO = {'thjexIclF9s': 'Tributo a Renato Andrade — “Siriema no Campo” (viola caipira, versão)', 'sPS09xta9Xo': 'John Williams — “La Catedral” (Barrios, violão)', 'c1QR2UNi4Do': 'Yoshida Brothers — “Kodo” (shamisen ao vivo)'}
for arq in sorted(glob.glob(str(RAIZ/'curadoria'/'rev*_*.json'))):
    for it in json.load(open(arq, encoding='utf-8')).get('itens', []):
        v = it['veredito']
        if v == 'remover': REM.add(it['id'])
        elif v == 'ajustar': AJ[it['id']] = it
        elif v == 'trocar_link' and it.get('substituto'): TROCA[it['id']] = it['substituto']['id']
for gid in list(por):
    novo = []
    for x in por[gid]:
        i = x['id']
        if i in REM: continue
        if i in AJ:
            a = AJ[i]
            if a.get('grupo_novo') and a['grupo_novo'] != gid: continue
            for c in ('voc', 'em', 'cena', 'md', 'nome'):
                if a.get(c) is not None: x[c] = a[c]
        if i in TROCA: x['id'] = TROCA[i]
        if i in NOME_NOVO: x['nome'] = NOME_NOVO[i]
        if x['id'] in NOME_NOVO: x['nome'] = NOME_NOVO[x['id']]
        novo.append(x)
    por[gid] = novo
novas = 0; add_em = {}
for gid, itens in por.items():
    for x in itens:
        i = x['id']
        if i in existentes:
            continue
        existentes.add(i); novas += 1
        tm = [gid[2:]] if gid.startswith('t-') else []
        m['faixas'].append({'k': i, 'nome': x['nome'], 'momento': x.get('nota',''), 'videos': [i], 'cena': x.get('cena','LMF'),
                            'tm': tm, 'voc': int(x.get('voc', 0)), 'em': x.get('em','calma'), 'md': x.get('md','p'),
                            'aviso': 'não conferida de ouvido'})
# mapa de grupos existentes na visão tema
tema = m['vistas']['tema']
achados = {g['id']: g for c in tema for g in c['grupos']}
cats = {c['id']: c for c in tema}
for c in plano['categorias_novas']:
    cats.setdefault(c['id'], None)
for gid, itens in por.items():
    meta = G.get(gid)
    if not meta: continue
    ids = [x['id'] for x in itens]
    if gid in achados:                                   # reforço de grupo existente
        g = achados[gid]
        g['keys'] += [i for i in ids if i not in g['keys']]
        continue
    cid = meta['categoria']
    if cats.get(cid) is None:
        c0 = next(c for c in plano['categorias_novas'] if c['id'] == cid)
        novo = {'id': cid, 'nome': c0['nome'], 'sub': c0['sub'], 'hue': c0['hue'], 'grupos': []}
        tema.append(novo); cats[cid] = novo
    g = {'id': gid, 'nome': meta['nome'], 'sub': meta['sub'], 'tags': [], 'hue': meta['hue'], 'keys': ids}
    cats[cid]['grupos'].append(g); achados[gid] = g
# cena e emoção
tem = {x['id']: x for lst in por.values() for x in lst}
for vis, pref, campo in (('cena', 'c-', 'cena'), ('emocao', 'e-', 'em')):
    for cat in m['vistas'][vis]:
        for g in cat['grupos']:
            for i, x in tem.items():
                if g['id'] == pref + str(x.get(campo)) and i not in g['keys']:
                    g['keys'].append(i)
for c in tema:
    c['grupos'] = [g for g in c['grupos'] if g['keys'] or not g['id'].startswith('t-')]
tema[:] = [c for c in tema if c['grupos']]
json.dump(m, open(R/'musicas.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('culturas: novas', novas, 'grupos com faixas', len(por))
