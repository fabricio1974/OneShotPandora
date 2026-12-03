#!/usr/bin/env python3
"""cenarios_raw.json -> musicrpg/catalogo/cenarios.json + PRONTAS (10 cenas) em index.html. Valida ids contra os catálogos."""
import json, pathlib, re, sys
RAIZ = pathlib.Path(__file__).resolve().parent; R = RAIZ.parent/'musicrpg'
raw = json.load(open(RAIZ/'curadoria'/'cenarios_raw.json', encoding='utf-8'))
M = json.load(open(R/'catalogo'/'musicas.json', encoding='utf-8')); A = json.load(open(R/'catalogo'/'ambientes.json', encoding='utf-8')); E = json.load(open(R/'catalogo'/'efeitos.json', encoding='utf-8'))
mk = {f['k']: f for f in M['faixas']}; ak = {x['k'] for g in A['grupos'] for x in g['faixas']}; ek = {g['id'] for g in E['grupos']}
grp = {g['id']: g for c in M['vistas']['tema'] for g in c['grupos']}
perd = []
def limpa(modo, cid, nome):
    global perd
    ks = []
    for k in modo.get('keys', []) + [k for g in modo.get('cb_grupos', []) for k in grp.get(g, {}).get('keys', [])[:int(modo.get('cb_n', 4))]]:
        if k in mk and k not in ks: ks.append(k)
        elif k not in mk: perd.append((cid, nome, 'musica', k))
    ambs = [[k, v] for k, v in modo.get('ambs', []) if k in ak]; perd += [(cid, nome, 'amb', k) for k, v in modo.get('ambs', []) if k not in ak]
    fx = [[g, v] for g, v in modo.get('fx', []) if g in ek]; perd += [(cid, nome, 'fx', g) for g, v in modo.get('fx', []) if g not in ek]
    return {'keys': ks[:int(modo.get('max', 16))], 'ambs': ambs[:4], 'fx': fx[:6], 'vol': modo.get('vol', 60), 'ambVol': modo.get('ambVol', 45)}
cens = []
for c in raw['cenarios']:
    o = {'id': c['id'], 'nome': c['nome'], 'cat': c['cat'], 'desc': c.get('desc', ''), 'calmo': limpa(c['calmo'], c['id'], 'calmo'), 'combate': limpa(c['combate'], c['id'], 'combate')}
    if c.get('aviso'): o['aviso'] = c['aviso']
    cens.append(o)
out = {'versao': 1, 'categorias': raw['categorias'], 'cenarios': cens}
json.dump(out, open(R/'catalogo'/'cenarios.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# cenas prontas
js = []
for c in raw['cenas']:
    if c['k'] not in mk or c['amb'] not in ak: perd.append((c['id'], 'cena', 'k/amb', c['k'] + '/' + c['amb'])); continue
    ex = [[k, v] for k, v in c.get('extra', []) if k in ak]; fx = [[g, v] for g, v in c.get('fx', []) if g in ek]
    js.append("  {id:%s, nome:%s, k:%s, amb:%s, vol:%d, ambVol:%d, extra:%s, fx:%s}" % (json.dumps(c['id']), json.dumps(c['nome'], ensure_ascii=False), json.dumps(c['k']), json.dumps(c['amb']), c.get('vol', 60), c.get('ambVol', 40), json.dumps(ex), json.dumps(fx)))
html = (R/'index.html').read_text(encoding='utf-8')
novo = "const PRONTAS = [\n" + ",\n".join(js) + "\n];"
html2, n = re.subn(r"const PRONTAS = \[[\s\S]*?\n\];", lambda m: novo, html, count=1); assert n == 1
(R/'index.html').write_text(html2, encoding='utf-8')
print('cenarios', len(cens), 'cenas', len(js), 'ids perdidos', len(perd)); [print(' ', p) for p in perd[:30]]
