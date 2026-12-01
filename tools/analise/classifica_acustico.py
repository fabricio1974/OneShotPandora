#!/usr/bin/env python3
"""Compara as medidas acústicas (analise_acustica/compacto) com a classificação atual do catálogo e propõe cena/md.
Não altera nada: gera relatorio_acustico.json (concordância, propostas e lista de discordâncias para ouvir)."""
import json, sys, glob, pathlib, collections
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, StratifiedKFold

PASTA = pathlib.Path(sys.argv[1])
CAT = pathlib.Path(sys.argv[2])
c = {}
for a in sorted(glob.glob(str(PASTA / 'compacto' / 'lote_*.json'))):
    c.update(json.load(open(a, encoding='utf-8')))
F = {f['k']: f for f in json.load(open(CAT, encoding='utf-8'))['faixas']}
ks = [k for k in c if k in F]

def feat(v):
    b = v['bandas']
    return [v['onsets_s'], v['perc'], np.log(v['rms'] + 1e-4), v['centroide'] / 1000, b['sub_grave'] + b['grave'],
            b['agudo_brilho'] * 100, v['pulso'], v['flat'] * 100, v['dinamica_db'], 1.0 if v['modo'] == 'menor' else 0.0,
            v['repeticao']]
X = np.array([feat(c[k]) for k in ks]); X = (X - X.mean(0)) / (X.std(0) + 1e-9)

alvos = {'ritmo': lambda f: f['cena'][0], 'tom': lambda f: f['cena'][1], 'metrica': lambda f: f['cena'][2], 'md': lambda f: f['md']}
rel = {'n': len(ks), 'concordancia': {}, 'propostas': {}, 'discordancias': []}
prop = collections.defaultdict(dict)
for nome, g in alvos.items():
    y = np.array([g(F[k]) for k in ks])
    cont = collections.Counter(y)
    if min(cont.values()) < 5:
        y_ok = np.array([cont[v] >= 5 for v in y]); Xs, ys, idx = X[y_ok], y[y_ok], np.where(y_ok)[0]
    else:
        Xs, ys, idx = X, y, np.arange(len(ks))
    clf = LogisticRegression(max_iter=2000, C=0.5, class_weight='balanced')
    cv = StratifiedKFold(5, shuffle=True, random_state=0)
    pred = cross_val_predict(clf, Xs, ys, cv=cv)
    proba = cross_val_predict(clf, Xs, ys, cv=cv, method='predict_proba')
    base = max(collections.Counter(ys).values()) / len(ys)
    rel['concordancia'][nome] = {'acerto_validacao_cruzada': round(float((pred == ys).mean()), 3), 'acerto_chutando_a_maioria': round(base, 3),
                                 'classes': dict(collections.Counter(ys))}
    for j, i in enumerate(idx):
        k = ks[i]
        if pred[j] != ys[j] and proba[j].max() >= 0.7:
            rel['discordancias'].append({'k': k, 'nome': F[k]['nome'], 'campo': nome, 'atual': ys[j], 'medidas_sugerem': pred[j], 'prob': round(float(proba[j].max()), 2)})
json.dump(rel, open('relatorio_acustico.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(rel['concordancia'], ensure_ascii=False, indent=1)); print(len(rel['discordancias']), 'discordâncias fortes')
