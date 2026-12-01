import json,re
r=json.load(open('/home/claude/oneshotpandora/tools/curadoria/sfx_r1.json'))
HUES=[130,150,30,200,215,10,270,45,185,330,100,240,20,160,290,60]
def cap(s): return s[:1].upper()+s[1:]
gr={}
for i in r['itens']:
    if i['caminho']!='A' or not i.get('id_youtube'): continue
    nome=i['cat']
    if i['sub']=='efeito': nome='Efeitos longos (YouTube)'
    g=gr.setdefault(nome,[])
    t={'k':i['id_youtube'],'nome':re.sub(r'\s*\(mesmo id\)','',i['nome']),'conf':i['confianca']}
    if i.get('riscos'): t['aviso']=i['riscos'][:160]
    g.append(t)
grupos=[]
for n,(nome,fs) in enumerate(sorted(gr.items(), key=lambda x:(x[0].startswith('Efeitos'),x[0]))):
    grupos.append({'id':'amb-%d'%n,'nome':cap(nome),'hue':HUES[n%len(HUES)],'faixas':fs})
cc0=[{'cat':cap(i['cat']),'sub':i['sub'],'nome':i['nome'],'url':i.get('url_pagina',''),'lic':i.get('licenca_lida',''),'conf':i['confianca']} for i in r['itens'] if i['caminho']=='B' and i.get('url_pagina','').startswith('http')]
json.dump({'versao':1,'grupos':grupos,'cc0':cc0,'exemplos':r.get('ambientes_exemplo',{})},open('/home/claude/oneshotpandora/musicrpg/catalogo/ambientes.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(grupos),sum(len(g['faixas']) for g in grupos),len(cc0))

# conferência de links (YouTube real): aplica trocas depois da geração
import subprocess, sys, pathlib
subprocess.run([sys.executable, str(pathlib.Path(__file__).parent / "aplica_ouvir.py")], check=False)
