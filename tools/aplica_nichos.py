#!/usr/bin/env python3
"""nichos_*.json -> musicas.json em grupos temáticos existentes (grupo_id). Idempotente."""
import json, glob, pathlib, re
RAIZ = pathlib.Path(__file__).resolve().parent; R = RAIZ.parent/'musicrpg'/'catalogo'
m = json.load(open(R/'musicas.json', encoding='utf-8'))
ex = {f['k'] for f in m['faixas']} | {v for f in m['faixas'] for v in f.get('videos', [])}
CENAS = {g['id'][2:] for c in m['vistas']['cena'] for g in c['grupos']}; EMS = {g['id'][2:] for c in m['vistas']['emocao'] for g in c['grupos']}
EMMAP = {'furia': 'tensao', 'medo': 'tensao', 'misterio': 'tensao', 'epico': 'solenidade'}
G = {g['id']: g for c in m['vistas']['tema'] for g in c['grupos']}; ID = re.compile(r'^[A-Za-z0-9_-]{11}$'); n = rej = 0
for arq in sorted(glob.glob(str(RAIZ/'curadoria'/'nichos_*.json'))):
    for x in json.load(open(arq, encoding='utf-8')):
        i = x.get('id', ''); g = G.get(x.get('grupo_id'))
        if not ID.match(i) or i in ex or not g: rej += 1; continue
        ex.add(i); md = 'c' if x.get('md') == 'c' else 'p'
        cena = x.get('cena') if x.get('cena') in CENAS else ('RGM' if md == 'c' else 'LMM'); em = EMMAP.get(x.get('em'), x.get('em')); em = em if em in EMS else ('tensao' if md == 'c' else 'calma')
        m['faixas'].append({'k': i, 'nome': x['nome'], 'momento': x.get('nota', ''), 'videos': [i], 'cena': cena, 'tm': [g['id'][2:] if g['id'].startswith('t-') else g['id']], 'voc': int(x.get('voc', 0)), 'em': em, 'md': md, 'aviso': 'não conferida de ouvido; duração e canal não verificados'})
        g['keys'].append(i); n += 1
        for vis, pref, val in (('cena', 'c-', cena), ('emocao', 'e-', em)):
            for c in m['vistas'][vis]:
                for gg in c['grupos']:
                    if gg['id'] == pref + val and i not in gg['keys']: gg['keys'].append(i)
if n: m['versao'] = m.get('versao', 0) + 1
json.dump(m, open(R/'musicas.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('nichos: novas', n, 'rejeitadas', rej)
