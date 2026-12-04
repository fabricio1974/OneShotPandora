#!/usr/bin/env python3
"""cenarios_raw.json -> musicrpg/catalogo/cenarios.json + PRONTAS (10 cenas) em index.html. Valida ids contra os catálogos."""
import json, pathlib, re, sys
RAIZ = pathlib.Path(__file__).resolve().parent; R = RAIZ.parent/'musicrpg'
raw = json.load(open(RAIZ/'curadoria'/'cenarios_raw.json', encoding='utf-8'))
import os
if os.path.exists(RAIZ/'curadoria'/'cenarios_raw2.json'):
    raw['cenarios'] += json.load(open(RAIZ/'curadoria'/'cenarios_raw2.json', encoding='utf-8'))['cenarios']
M = json.load(open(R/'catalogo'/'musicas.json', encoding='utf-8')); A = json.load(open(R/'catalogo'/'ambientes.json', encoding='utf-8')); E = json.load(open(R/'catalogo'/'efeitos.json', encoding='utf-8'))
mk = {f['k']: f for f in M['faixas']}; ak = {x['k'] for g in A['grupos'] for x in g['faixas']}; ek = {g['id'] for g in E['grupos']}
grp = {g['id']: g for c in M['vistas']['tema'] for g in c['grupos']}
perd = []
import re as _re
RUIM_AMB = _re.compile(r'star wars|spaceship|bespin|sullust|cyberpunk|sci-?fi|heartbeat|batimento|\bmusic\b|música|rpg music|& ambience|and music', _re.I)
RUIM_MUS = _re.compile(r'cyberpunk|darksynth|synthwave|chiptune|8-?bit', _re.I)
amb_nome = {x['k']: x['nome'] for g in A['grupos'] for x in g['faixas']}
CUR = {c['id']: c['nome'] + ' ' + c.get('desc', '') + ' ' + c['cat'] for c in raw['cenarios']}

def auto_fxr(cid, nome, modo):
    t = (cid + ' ' + (CUR.get(cid, ''))).lower(); r = []
    if nome == 'combate':
        r += ['espada-choque', 'espada-golpe', 'impacto-leve']
        for kws, gs in ((('cripta','cemit','morto','assombr','necro','terror','ravenloft','strahd','gotic','ritual','berserk','souls'), ['morto-vivo','cr-sombra']), (('floresta','selva','bosque','mononoke','pantano','feywild','druida'), ['cr-fera','fs-lobo-uivando']), (('montanha','gigante','vulcao','tundra','neve'), ['cr-gigante','cr-ogro']), (('dragao','vulcao','witcher','skyrim','tolkien','senhor'), ['fs-rugido-de-dragao-monstro','rugido']), (('caverna','subterr','masmorra','esgoto','underdark','ruina'), ['cr-gosma','cr-grunhido','cr-ogro']), (('mar','navio','pirata','porto','costa'), ['madeira-impacto','fs-explosao']), (('mago','torre','biblioteca','arcan','magia','feerico','planos'), ['feitico-fogo','feitico-raio']), (('castelo','cerco','guerra','batalha','arena','campo','viking'), ['placa','fs-flecha','fs-explosao']), (('ladrao','heist','guilda','cidade','taverna','mercado'), ['faca','soco','quebra'])):
            if any(k in t for k in kws): r += gs
    else:
        for kws, gs in ((('taverna','cidade','mercado','vila'), ['moedas','porta']), (('masmorra','cripta','caverna','ruina'), ['trinco','passos-pedra']), (('floresta','estrada','planicie'), ['passos-grama'])):
            if any(k in t for k in kws): r += gs
    out = []
    for g in r:
        if g not in out: out.append(g)
    return out[:8]
def limpa(modo, cid, nome):
    global perd
    ks = []
    for k in modo.get('keys', []) + [k for g in modo.get('cb_grupos', []) for k in grp.get(g, {}).get('keys', [])[:int(modo.get('cb_n', 4))]]:
        if k in mk and RUIM_MUS.search(mk[k]['nome']): perd.append((cid, nome, 'musica-ruim', k))
        elif k in mk and k not in ks: ks.append(k)
        elif k not in mk: perd.append((cid, nome, 'musica', k))
    ambs = [[k, v] for k, v in modo.get('ambs', []) if k in ak and not RUIM_AMB.search(amb_nome.get(k, ''))]; perd += [(cid, nome, 'amb', k) for k, v in modo.get('ambs', []) if k not in ak]
    fx = [[g, v] for g, v in modo.get('fx', []) if g in ek]; perd += [(cid, nome, 'fx', g) for g, v in modo.get('fx', []) if g not in ek]
    fxr = [g for g in modo.get('fxr', auto_fxr(cid, nome, modo)) if g in ek and g not in {x[0] for x in fx}][:8]
    return {'fxr': fxr, 'keys': ks[:int(modo.get('max', 16))], 'ambs': ambs[:4], 'fx': fx[:6], 'vol': modo.get('vol', 60), 'ambVol': modo.get('ambVol', 45)}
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
