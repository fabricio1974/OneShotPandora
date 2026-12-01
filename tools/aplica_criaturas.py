#!/usr/bin/env python3
"""Acrescenta músicas de combate por criatura (tools/curadoria/combate_*.json) ao musicas.json.
Idempotente (ignora ids que já existem). Rode depois de build_musicrpg_catalogo.py e aplica_ouvir.py."""
import json, glob, pathlib
RAIZ = pathlib.Path(__file__).resolve().parent
R = RAIZ.parent / 'musicrpg' / 'catalogo'
GRUPOS = [  # slug, nome, subtítulo, hue
 ('dragao','Dragões','Do dragão branco ao ancião das chamas',8),
 ('gigante','Gigantes','Passos que sacodem o chão',28),
 ('demonio','Demônios e diabos','Fogo, pacto e traição',350),
 ('morto-vivo','Mortos-vivos','Esqueletos, vampiros e liches',280),
 ('orc-goblin','Orcs e goblins','Hordas, tambores e emboscada',95),
 ('fera','Feras','Lobos, aranhas, ursos e lobisomens',120),
 ('bandido-cavaleiro','Bandidos e cavaleiros negros','Aço contra aço',210),
 ('marinho-pirata','Mar e piratas','Monstros das ondas e abordagem',195),
 ('chefe-final','Chefe final','O vilão supremo',0),
 ('mago-sombrio','Magos sombrios e feéricos','Bruxas, elementais e feitiços',300),
 ('aberracao','Aberrações','Horrores que a mente não aceita',320),
 ('constructo','Constructos e golens','Pedra, ferro e ordem cega',45),
 ('cerco-massa','Cerco e batalha em massa','Exércitos e muralhas',20),
 ('duelo','Duelo','Um rival, uma lâmina',60),
 ('emboscada','Emboscada e perseguição','Corra',165),
]
m = json.load(open(R/'musicas.json', encoding='utf-8'))
existentes = {f['k'] for f in m['faixas']}
por = {}
for arq in sorted(glob.glob(str(RAIZ/'curadoria'/'combate_*.json'))):
    d = json.load(open(arq, encoding='utf-8'))
    for x in (d if isinstance(d, list) else d.get('faixas', [])):
        por.setdefault(x['criatura'], []).append(x)
novas = 0
for slug, itens in por.items():
    for x in itens:
        i = x['id']
        if i in existentes:
            continue
        existentes.add(i)
        m['faixas'].append({'k': i, 'nome': x['nome'], 'momento': x.get('nota',''), 'videos': [i], 'cena': x.get('cena','RGM'),
                            'tm': [], 'voc': int(x.get('voc', 0)), 'em': x.get('em','tensao'), 'md': 'c',
                            'aviso': 'não conferida de ouvido'})
        novas += 1
# vista de tema: nova categoria
gs = []
for slug, nome, sub, hue in GRUPOS:
    keys = [x['id'] for x in por.get(slug, [])]
    if keys:
        gs.append({'id': 't-' + slug, 'nome': nome, 'sub': sub, 'tags': [], 'hue': hue, 'keys': keys})
m['vistas']['tema'] = [c for c in m['vistas']['tema'] if c['id'] != 'tc-crt']
if gs:
    m['vistas']['tema'].insert(0, {'id': 'tc-crt', 'nome': 'Combate por criatura', 'sub': 'Temas de luta para cada tipo de inimigo', 'hue': 8, 'grupos': gs})
# vistas de cena e emoção: acrescenta as chaves nos grupos que já existem
tem = {x['id']: x for lst in por.values() for x in lst}
for vis, pref, campo in (('cena', 'c-', 'cena'), ('emocao', 'e-', 'em')):
    for cat in m['vistas'][vis]:
        for g in cat['grupos']:
            for i, x in tem.items():
                if g['id'] == pref + str(x.get(campo)) and i not in g['keys']:
                    g['keys'].append(i)
json.dump(m, open(R/'musicas.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('criaturas: novas', novas, 'grupos', len(gs))
