#!/usr/bin/env python3
"""Rodar SEMPRE depois de aplica_culturas.py e aplica_obras.py (que recolocam faixas removidas).
Aplica vereditos de tools/curadoria/ver_r4_*.json ao musicas.json (idempotente).
Formato: lista de {"id","veredito":"ok|ajustar|remover","motivo", e opcionais voc/em/cena/md/nome}.
remover: tira a faixa de faixas[] e de toda lista 'keys' das vistas. ajustar: troca os campos informados.
ok com "conferida": true remove o aviso 'não conferida de ouvido' só se "ouvido": true (nunca por metadados)."""
import json, glob, pathlib
RAIZ = pathlib.Path(__file__).resolve().parent
arq = RAIZ.parent / 'musicrpg' / 'catalogo' / 'musicas.json'
m = json.load(open(arq, encoding='utf-8'))
V = {}
for f in sorted(glob.glob(str(RAIZ / 'curadoria' / 'ver_r4_*.json'))):
    for x in json.load(open(f, encoding='utf-8')): V[x['id']] = x
rem = {i for i, x in V.items() if x['veredito'] == 'remover'}
F = {f['k']: f for f in m['faixas']}
n_aj = 0
for i, x in V.items():
    if x['veredito'] == 'ajustar' and i in F:
        for c in ('voc', 'em', 'cena', 'md', 'nome'):
            if x.get(c) is not None and F[i].get(c) != x[c]: F[i][c] = x[c]; n_aj += 1
antes = len(m['faixas'])
m['faixas'] = [f for f in m['faixas'] if f['k'] not in rem]
def limpa(o):
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k == 'keys' and isinstance(v, list): o[k] = [i for i in v if i not in rem]
            else: limpa(v)
    elif isinstance(o, list):
        for v in o: limpa(v)
limpa(m['vistas'])
for cat in m['vistas'].values():
    if isinstance(cat, list):
        for c in cat:
            if isinstance(c, dict) and 'grupos' in c: c['grupos'] = [g for g in c['grupos'] if g.get('keys')]
json.dump(m, open(arq, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('removidas', antes - len(m['faixas']), 'campos ajustados', n_aj, 'total', len(m['faixas']))
