#!/usr/bin/env python3
"""Baixa os efeitos sonoros CC0 listados em musicrpg/catalogo/ambientes.json (campo "cc0") para musicrpg/sons/.

Uso (no seu computador, com internet):
    python tools/baixar_cc0.py                 # pede a chave da API do Freesound (não fica salva)
    set FREESOUND_KEY=xxxx & python tools/baixar_cc0.py      (Windows)
    FREESOUND_KEY=xxxx python tools/baixar_cc0.py            (Linux/Mac)
    python tools/baixar_cc0.py --teste 3       # baixa só 3, para conferir se funciona

Chave grátis: entre em https://freesound.org/apiv2/apply e crie uma credencial ("API key").

O que faz:
  - Freesound (cerca de 70 itens): consulta a API, CONFERE a licença de cada som (só aceita CC0) e baixa a
    pré-escuta em MP3 de alta qualidade (a API entrega isso sem login; o arquivo original exigiria login).
  - OpenGameArt e Kenney (17 itens) são pacotes .zip com vários sons: o script só lista o endereço de cada um
    em sons/PACOTES_MANUAIS.txt, para você baixar à mão e conferir a licença.
  - Escreve sons/sons.json com nome, autor, link, licença e duração de cada arquivo.
Pode rodar de novo: o que já foi baixado é pulado.
"""
import os, re, sys, json, time, argparse, getpass, urllib.request, urllib.error, urllib.parse

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AMB = os.path.join(RAIZ, 'musicrpg', 'catalogo', 'ambientes.json')
SONS = os.path.join(RAIZ, 'musicrpg', 'sons')
CC0 = ('creativecommons.org/publicdomain/zero/1.0',)
MAX_DUR_S = 300          # pré-escutas maiores que isso são puladas (ambientes longos já tocam pelo YouTube)

def get(url, binario=False, tentativas=4):
    for t in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'MusicRPG-baixar-cc0/1.0'})
            with urllib.request.urlopen(req, timeout=60) as r:
                d = r.read()
            return d if binario else json.loads(d.decode('utf-8'))
        except urllib.error.HTTPError as e:
            if e.code == 429:   # limite de pedidos: espera e tenta de novo
                time.sleep(15 * (t + 1)); continue
            if e.code in (401, 403): raise SystemExit('Chave recusada (HTTP %d). Confira a chave da API do Freesound.' % e.code)
            if e.code == 404: return None
            if t == tentativas - 1: raise
        except (urllib.error.URLError, TimeoutError):
            if t == tentativas - 1: raise
        time.sleep(2 * (t + 1))
    return None

def id_freesound(url):
    m = re.search(r'freesound\.org/.*?/(\d+)/?$', url)
    return int(m.group(1)) if m else None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--teste', type=int, default=0, help='baixa só N sons')
    a = ap.parse_args()
    chave = os.environ.get('FREESOUND_KEY') or getpass.getpass('Chave da API do Freesound (não aparece e não fica salva): ').strip()
    cc0 = json.load(open(AMB, encoding='utf-8'))['cc0']
    os.makedirs(SONS, exist_ok=True)
    man_path = os.path.join(SONS, 'sons.json')
    man = json.load(open(man_path, encoding='utf-8')) if os.path.exists(man_path) else {}
    manuais, falhas, pulados, feitos = [], [], [], 0
    fs = [(c, id_freesound(c['url'])) for c in cc0 if 'freesound.org' in c['url']]
    manuais = [c for c in cc0 if 'freesound.org' not in c['url']]
    sem_id = [c for c, i in fs if not i]; fs = [(c, i) for c, i in fs if i]
    print('Freesound: %d sons | pacotes para baixar à mão: %d | links sem id: %d' % (len(fs), len(manuais), len(sem_id)))
    for n, (c, sid) in enumerate(fs, 1):
        if a.teste and feitos >= a.teste: break
        chave_m = str(sid)
        arq = os.path.join(SONS, chave_m + '.mp3')
        if chave_m in man and os.path.exists(arq): continue
        info = get('https://freesound.org/apiv2/sounds/%d/?fields=id,name,username,license,duration,previews&token=%s' % (sid, urllib.parse.quote(chave)))
        if not info: falhas.append((c['nome'], 'som não encontrado (apagado?)')); print('  [%d/%d] NÃO ACHEI %s' % (n, len(fs), c['url'])); continue
        if not any(x in info.get('license', '') for x in CC0):
            pulados.append((c['nome'], info.get('license'))); print('  [%d/%d] PULADO (licença %s): %s' % (n, len(fs), info.get('license'), info['name'])); continue
        if info.get('duration', 0) > MAX_DUR_S:
            pulados.append((c['nome'], 'longo demais: %ds' % info['duration'])); print('  [%d/%d] PULADO (longo, %ds): %s' % (n, len(fs), info['duration'], info['name'])); continue
        url_prev = (info.get('previews') or {}).get('preview-hq-mp3')
        dados = get(url_prev, binario=True) if url_prev else None
        if not dados: falhas.append((c['nome'], 'sem pré-escuta')); continue
        open(arq, 'wb').write(dados)
        man[chave_m] = {'arquivo': chave_m + '.mp3', 'cat': c['cat'], 'sub': c['sub'], 'nome': info['name'], 'autor': info['username'],
                        'url': c['url'], 'licenca': 'CC0 (conferida na API do Freesound)', 'dur': round(info['duration'], 1)}
        json.dump(man, open(man_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        feitos += 1; print('  [%d/%d] ok  %-34s %s (%.0fs)' % (n, len(fs), c['cat'][:34], info['name'][:40], info['duration']))
        time.sleep(0.6)
    with open(os.path.join(SONS, 'PACOTES_MANUAIS.txt'), 'w', encoding='utf-8') as f:
        f.write('Pacotes (zip) para baixar à mão; confira a licença na própria página antes de usar:\n\n')
        for c in manuais: f.write('%s | %s\n  %s\n  licença anotada: %s\n\n' % (c['cat'], c['nome'], c['url'], c['lic']))
        for c in sem_id: f.write('(link do Freesound sem id numérico) %s | %s\n  %s\n\n' % (c['cat'], c['nome'], c['url']))
    print('\nBaixados agora: %d | no total em sons.json: %d | pulados: %d | falhas: %d' % (feitos, len(man), len(pulados), len(falhas)))
    for n, m in pulados: print('  pulado:', n, '-', m)
    for n, m in falhas: print('  falha: ', n, '-', m)
    print('Arquivos em: ' + SONS + '\nPróximo passo: me envie a pasta musicrpg/sons (ou faça commit dela) e eu ligo os sons aos pads.')

if __name__ == '__main__':
    main()
