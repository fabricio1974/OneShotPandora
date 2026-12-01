import json
d=json.load(open('/tmp/musicas_v2.json'))
F=d['faixas']
CUR=json.load(open('/home/claude/oneshotpandora/tools/curadoria/final.json'))
AJ={}
for x in CUR['ajustes']: AJ.setdefault(x['acao'],{})[x['k']]=x['valor']
REM={x['k'] for x in CUR['removidas']}|set(AJ.get('remover',{}))
F=[t for t in F if t['k'] not in REM]
def has(t,*ks): n=t['nome']; return any(k in n for k in ks)
VOC_ART=['Huun-Huur-Tu','Alash','Yat-Kha','The HU','Wardruna','Tengger','Nine Treasures','Heilung','Danheim','“O vis','“Spiritus','“O vos','“Ave gen','“O ignis','“O virtus','“Columba','“Ordo','Carl Orff','Verdi','Réquiem','Pergolesi','Purcell','Allegri','Tallis','Fauré','Lauridsen','Lucy Rose','Lyn —','Górecki','Lisa Gerrard','Itsumo Nando','Tabi no Tochuu','Chiisana','Kainé','Une vie à t','Une vie à peindre','Lost Voice','Poème d','Pärt']
TEMAS={
 'fr':['Debussy','Satie','Saint-Saëns','Boëllmann','Widor','Vierne','Messiaen','Testard','Ravel','Fauré','Tiersen'],
 'it':['Vivaldi','Morricone','Albinoni','Pergolesi','Verdi','Einaudi'],
 'jp':['Hisaishi','Kitamura','Sakuraba','Kodo','Yamato','Kōda','Konosuba','Tabi no Tochuu','Flying Witch','Kino no Tabi','Natsume','Yokohama','Shōjo','Evan Call','MONACA','Lyn —','Zelda','Bloodborne','Dark Souls'],
 'nr':['Heilung','Wardruna','Danheim','Sibelius','Arnalds','Jóhannsson'],
 'ca':['Huun-Huur-Tu','Alash','Yat-Kha','The HU','Tengger','Nine Treasures'],
 'de':['Bach —','Beethoven','Mozart','Schubert','Wagner','Orff','Strauss','Mendelssohn'],
 'ru':['Stravinsky','Prokofiev','Shostakovich','Khachaturian','Mussorgsky','Rachmaninoff','Smetana','Dvořák','Górecki','Penderecki','Ligeti'],
 'uk':['Holst','Elgar','Purcell','Tallis'],
 'cin':['Hans Zimmer','John Williams','Horner','Trevor Jones','Powell','Junkie XL','Two Steps','Jason Graves','Zuckerman','Heitor Pereira','Howard Shore','Badelt','Fiedel','Herrmann','Morricone','Marianelli','Mansell','Jóhannsson','Dragon Rider'],
 'cla':['Bach —','Beethoven','Mozart','Vivaldi','Schubert','Chopin','Wagner','Strauss','Shostakovich','Stravinsky','Prokofiev','Dvořák','Khachaturian','Mussorgsky','Smetana','Mendelssohn','Ravel','Holst','Elgar','Sibelius','Rachmaninoff','Saint-Saëns','Barber','Albinoni'],
 'pia':['Satie','Debussy','Chopin','Einaudi','Tiersen','Sanpo','Arnalds','Schubert'],
 'gam':['Testard','Kitamura','Sakuraba','Larkin','Lyn —','MONACA','Zelda','Jason Graves','Bloodborne'],
 'ani':['Hisaishi','Evan Call','Kōda','Konosuba','Tabi no Tochuu','Flying Witch','Kino no Tabi','Natsume','Yokohama','Shōjo','Lucy Rose','Zuckerman'],
 'sac':['“O vis','“Spiritus','“O vos','“Ave gen','“O ignis','“O virtus','“Columba','“Ordo','Pärt','Messiaen','Allegri','Tallis','Pergolesi','Fauré','Lauridsen','Verdi','Réquiem','Boëllmann','Widor','Vierne','Passacaglia'],
 'exp':['Ligeti','Penderecki','Philip Glass','Górecki','Jóhannsson','Max Richter','Mansell','Herrmann','Messiaen'],
 'per':['Kodo','Yamato','Junkie XL'],
 'inv':['Jóhannsson','Max Richter','Philip Glass','Ligeti','Gnossienne','Herrmann','Mansell','Penderecki','Near Light','Radiance'],
 'lar':['Satie','Einaudi','Tiersen','Marianelli','Poème d','Une vie à peindre','Our Painted Family','Sanpo','Rêverie','Nimrod'],
}
for t in F:
    t['tm']=[k for k,ks in TEMAS.items() if has(t,*ks)]
    if has(t,*VOC_ART): t['voc']=1
for t in F:
    k=t['k']
    if k in AJ.get('tema',{}): t['tm']=list(AJ['tema'][k])
    if k in AJ.get('cena',{}): t['cena']=AJ['cena'][k]
    if k in AJ.get('marcar_voc',{}):
        if AJ['marcar_voc'][k]: t['voc']=1
        else: t.pop('voc',None)
    if 'uk' in t['tm']: t['tm']=[x for x in t['tm'] if x!='uk']+(['cla'] if 'cla' not in t['tm'] else [])
have={t['k'] for t in F}
for n in CUR['faixas']:
    if n['k'] in have: continue
    t={'k':n['k'],'nome':n['nome'],'momento':n.get('momento',''),'videos':n['videos'],'cena':n.get('cena',''),'tm':n['tm']}
    if n.get('voc'): t['voc']=1
    if n.get('status')=='manter_com_aviso': t['aviso']=n.get('aviso','não conferida de ouvido')
    F.append(t); have.add(n['k'])
import os,sys
FIL=os.environ.get('FILTROS','/home/claude/oneshotpandora/tools/curadoria/filtros_final.json')
if os.path.exists(FIL):
    fl={x['k']:x for x in json.load(open(FIL))['faixas']}
    for t in F:
        x=fl.get(t['k'])
        if not x: continue
        t['em']=x['em']; t['md']=x['md']
        c=x.get('cena') or (x.get('cena_sugerida') if x.get('cena_ok') is False else None)
        if c: t['cena']=c
        for a in x.get('tm_ajuste',[]) or []:
            if a[0]=='+' and a[1:] not in t['tm']: t['tm'].append(a[1:])
            elif a[0]=='-' and a[1:] in t['tm']: t['tm'].remove(a[1:])
for t in F:
    if t.get('k') in ('Hxh0Lv-krHc',): pass
CAT_T=[('Lugares e culturas',[('fr','França','Acordeão, musette, Amélie e piano impressionista',215),('it','Itália','Mandolim, tarantela, Nino Rota e Morricone',20),('es','Espanha','Violão flamenco e guitarra clássica',5),('ir','Irlanda e Escócia','Gaita, violino e flauta celta',140),('de','Alemanha e Áustria','Valsa vienense, polca e barroco',45),('ru','Rússia e Leste Europeu','Balalaica, cossaco e sinfonias',280),('gr','Grécia e Mediterrâneo','Bouzouki e sirtaki',195),('ar','Oriente Médio','Oud, qanun e ney',30),('ia','Índia','Sitar, tabla e ragas',25),('cn','China','Erhu, guzheng e pipa',355),('jp','Japão','Koto, shakuhachi, taiko, anime e games',350),('br','Brasil instrumental','Choro, violão e bandolim',120),('mx','México e América Latina','Mariachi, tango e violão',15),('nr','Nórdico e ancestral','Frio, ritual e paisagem',200),('ca','Ásia Central e Mongólia','Estepes e cavalaria',35)]),
 ('Imaginários de fantasia',[('med','Medieval e taverna','Alaúde, flauta e tambor de mão',40),('elf','Floresta élfica','Flauta, harpa e luz entre as árvores',150),('cor','Corte real e baile','Valsa, minueto e barroco festivo',300),('mar','Piratas e mar','Acordeão, rabeca e canção de marinheiro',200),('fa','Faroeste','Violão, harmônica e assobio',30),('cig','Cigano e Balcãs','Violino, cimbalom e clarinete',350)]),
 ('Estilos',[('cin','Orquestral de cinema','Trilhas de filmes',30),('cla','Clássica e romântica','Orquestra, piano e câmara',55),('pia','Piano e intimista','Para conversa e memória',175),('gam','Games','Souls, Hollow Knight, Zelda, Expedition 33',150),('ani','Anime e fantasia leve','Viagem, cotidiano e aventura',330),('sac','Sacro e órgão','Coral, órgão e réquiem',265),('exp','Experimental e sombrio','Ligeti, Penderecki, Glass',285),('per','Tambores e percussão','Taiko e ritmos marcados',10)]),
 ('Usos na mesa',[('inv','Investigação e mistério','Pistas, segredos, algo errado',250),('lar','Lar, família e memória','Casa, afeto, lembrança',40)])]
byk={t['k']:t for t in F}
def keys_t(i): return [t['k'] for t in F if i in t['tm']]
vistas={'cena':[],'emocao':[],'tema':[]}
CAT_C=[('Perigo, pânico e pavor',8,['RGM','RGF','LGM','LGF'],'o grave que pesa: ameaça, fuga, chefe e luto sombrio'),
 ('Horror',280,['REF','LEF'],'extremos: o que não deveria existir'),
 ('Heroísmo e esperança',45,['RAM','RAF','LAM','LAF'],'o agudo em que os jogadores brilham'),
 ('Calma, viagem e leveza',170,['RMM','RMF','LMM','LMF'],'médio: estrada, conversa e descanso')]
C={c['cod']:c for c in d['cenas']}
for nome,h,cods,sub in CAT_C:
    vistas['cena'].append({'id':'cc-'+cods[0],'nome':nome,'sub':sub,'hue':h,'grupos':[{'id':'c-'+c,'nome':C[c]['nome'],'sub':C[c]['sub'] or '','tags':[C[c]['rit'],C[c]['tom'],C[c]['com']],'hue':h,'keys':[t['k'] for t in F if t['cena']==c]} for c in cods]})
sem=[t['k'] for t in F if not t['cena']]
vistas['cena'].append({'id':'cc-outras','nome':'Outras músicas','sub':'ainda sem tipo de cena definido','hue':200,'grupos':[{'id':'c-outras','nome':'Sem tipo definido','sub':'','tags':[],'hue':200,'keys':sem}]})
HUE={'tristeza':215,'saudade':320,'esperanca':135,'calma':180,'maravilha':270,'tensao':0,'solenidade':38,'alegria':55}
E={e['k']:e for e in d['emocoes']}
for nome,ks,sub in [('Dor e perda',['tristeza','saudade'],'luto e memória'),('Luz e conforto',['esperanca','calma','alegria'],'consolo, descanso e leveza'),('Mistério e grandeza',['maravilha','tensao','solenidade'],'o que impressiona ou inquieta')]:
    vistas['emocao'].append({'id':'ec-'+ks[0],'nome':nome,'sub':sub,'hue':HUE[ks[0]],'grupos':[{'id':'e-'+k,'nome':E[k]['nome'],'sub':E[k]['sub'],'tags':[],'hue':HUE[k],'keys':[t['k'] for t in F if (t.get('em')==k if 'em' in t else t['k'] in E[k]['faixas'])]} for k in ks]})
for nome,gs in CAT_T:
    vistas['tema'].append({'id':'tc-'+gs[0][0],'nome':nome,'sub':'','hue':gs[0][3],'grupos':[{'id':'t-'+i,'nome':n,'sub':s,'tags':[],'hue':h,'keys':keys_t(i)} for i,n,s,h in gs]})
# pastas pré-configuradas
def cena(c,n): return [t['k'] for t in F if t['cena']==c and not t.get('voc')][:n]
mansao=[t['k'] for t in F if has(t,'Une vie à peindre','Une vie à t','Lost Voice','Poème d','Manor','“Verso”')]
presets=[{'id':'p-cidade1','nome':'Cidade 1','keys':cena('LMM',6)+cena('RMF',3)},
 {'id':'p-inimigo1','nome':'Inimigo 1','keys':cena('RGM',6)+cena('RGF',3)},
 {'id':'p-floresta','nome':'Floresta','keys':cena('LMF',6)+cena('RMM',3)},
 {'id':'p-mansao','nome':'Mansão (Expedition 33)','keys':mansao}]
out={'versao':4,'faixas':F,'vistas':vistas,'presets':presets,'legado':d['legado']}
json.dump(out,open('/home/claude/oneshotpandora/musicrpg/catalogo/musicas.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(F),sum(1 for t in F if t.get('voc')),'vocais;',{i:len(keys_t(i)) for i in TEMAS}); print([ (p['nome'],len(p['keys'])) for p in presets]); print([byk[k]['nome'] for k in mansao])

# conferência de links (YouTube real): aplica trocas depois da geração
import subprocess, sys, pathlib
subprocess.run([sys.executable, str(pathlib.Path(__file__).parent / "aplica_ouvir.py")], check=False)

subprocess.run([sys.executable, str(pathlib.Path(__file__).parent / "aplica_criaturas.py")], check=False)

subprocess.run([sys.executable, str(pathlib.Path(__file__).parent / "aplica_culturas.py")], check=False)
subprocess.run([sys.executable, str(pathlib.Path(__file__).parent / "aplica_obras.py")], check=False)
