#!/usr/bin/env python3
"""Mescla tools/curadoria/amb_r2_*.json em musicrpg/catalogo/ambientes.json (idempotente).
Rodar depois de build_ambientes.py. Dedupe por id de vídeo e por nome de grupo normalizado."""
import json, re, glob, unicodedata, pathlib, sys
RAIZ = pathlib.Path(__file__).resolve().parent.parent
ALVO = RAIZ / 'musicrpg/catalogo/ambientes.json'
FAMS = [
 ('natureza','Natureza e paisagens',130), ('clima','Clima e fenômenos',210),
 ('cidade','Cidades, vilas e lugares',30), ('masmorra','Masmorras, ruínas e subterrâneo',270),
 ('mar','Mar, viagem e acampamento',190), ('guerra','Guerra e criaturas',5),
 ('magia','Magia, planos e espaço',290), ('longos','Efeitos longos',60)]
LETRA_FAM = {'A':'natureza','B':'clima','C':'cidade','D':'masmorra','E':'mar','F':'guerra','G':'magia'}
EXISTENTES = {  # grupos antigos -> família
 'biblioteca silenciosa':'cidade','campo de batalha distante':'guerra','castelo / salao de pedra':'cidade',
 'caverna / masmorra gotejando':'masmorra','chuva':'clima','cidade / mercado medieval':'cidade',
 'cripta / cemiterio':'masmorra','deserto / vento':'natureza','floresta a noite':'natureza','floresta de dia':'natureza',
 'fogueira':'mar','mar / porto':'mar','navio rangendo':'mar','neve / frio':'clima','pantano':'natureza',
 'taverna cheia':'cidade','tempestade com trovoes':'clima','vento em montanha':'natureza','vila a noite':'cidade',
 'vulcao / forja':'masmorra','efeitos longos youtube':'longos','fogueira de acampamento':'mar','mar / porto com ondas':'mar'}
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = re.sub(r'\s*/\s*', ' / ', s)
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9/ ]+', ' ', s)).strip()
ID_OK = re.compile(r'^[A-Za-z0-9_-]{11}$')
def faixa(f):
    if not ID_OK.match(f.get('k', '')): return None
    o = {'k': f['k'], 'nome': (f.get('nome') or f['k'])[:90], 'conf': f.get('conf') or 'provavel'}
    for c in ('canal', 'dur'):
        if f.get(c): o[c] = str(f[c])[:40]
    if f.get('aviso'): o['aviso'] = str(f['aviso'])[:160]
    return o
def main():
    d = json.loads(ALVO.read_text(encoding='utf-8'))
    por_nome = {norm(g['nome']): g for g in d['grupos']}
    vistos = {f['k'] for g in d['grupos'] for f in g['faixas']}
    for g in d['grupos']:
        g['fam'] = g.get('fam') or EXISTENTES.get(norm(g['nome']), '')
    stats = {'grupos_novos': 0, 'faixas_novas': 0, 'descartadas': 0}
    n_id = 0
    for arq in sorted(glob.glob(str(RAIZ / 'tools/curadoria/amb_r2_*.json'))):
        letra = pathlib.Path(arq).stem.split('_')[-1]; fam_padrao = LETRA_FAM.get(letra, '')
        try: j = json.loads(pathlib.Path(arq).read_text(encoding='utf-8'))
        except Exception as e: print('JSON inválido', arq, e); continue
        pend = [(g, g.get('nome', ''), fam_padrao) for g in j.get('grupos', [])]
        pend += [({'faixas': e.get('faixas', [])}, e.get('nome_grupo', ''), None) for e in j.get('extra_existentes', [])]
        for g, nome, fam in pend:
            if not nome: continue
            chave = norm(nome); alvo = por_nome.get(chave)
            novas = []
            for f in g.get('faixas', []):
                o = faixa(f)
                if not o or o['k'] in vistos: stats['descartadas'] += 1; continue
                vistos.add(o['k']); novas.append(o)
            if not novas: continue
            if not alvo:
                n_id += 1
                fam_id = g.get('fam') if g.get('fam') in dict((a, 1) for a, _, _ in FAMS) else fam
                alvo = {'id': 'a2-' + re.sub(r'[^a-z0-9]+', '-', chave)[:30].strip('-'), 'nome': nome, 'hue': 0, 'fam': fam_id or '', 'faixas': []}
                d['grupos'].append(alvo); por_nome[chave] = alvo; stats['grupos_novos'] += 1
            tags = list(dict.fromkeys((alvo.get('tags') or []) + [str(t)[:30] for t in g.get('tags', [])]))[:12]
            if tags: alvo['tags'] = tags
            alvo['faixas'] += novas; stats['faixas_novas'] += len(novas)
    # ids únicos
    usados = set()
    for g in d['grupos']:
        base = g['id']; i = 2
        while g['id'] in usados: g['id'] = f'{base}-{i}'; i += 1
        usados.add(g['id'])
    # hue por família com variação; ordena por família e nome
    ordem = {f: i for i, (f, _, _) in enumerate(FAMS)}; hue = {f: h for f, _, h in FAMS}
    cont = {}
    d['grupos'].sort(key=lambda g: (ordem.get(g.get('fam', ''), 99), norm(g['nome'])))
    for g in d['grupos']:
        c = cont.get(g.get('fam', ''), 0); cont[g.get('fam', '')] = c + 1
        g['hue'] = (hue.get(g.get('fam', ''), 200) + (c % 5) * 8) % 360
    d['familias'] = [{'id': f, 'nome': n, 'hue': h} for f, n, h in FAMS if any(g.get('fam') == f for g in d['grupos'])]
    d['versao'] = 2
    ALVO.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(stats, 'total grupos', len(d['grupos']), 'faixas', sum(len(g['faixas']) for g in d['grupos']))
main()
