import json
d=json.load(open('/tmp/musicas_v2.json'))
F=d['faixas']
# faixa extra (Mansão de Expedition 33)
F.append({"k":"hIsHu8pSZYc","nome":"Lorien Testard — “The Manor: Our Painted Family” (Expedition 33)","momento":"A família Dessendre na mansão. Link não conferido: se não tocar, pule.","videos":["hIsHu8pSZYc","STEEQPieBgM"],"cena":""})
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
CAT_T=[('Lugares e culturas',[('fr','França','Impressionismo, órgão e a trilha de Expedition 33',215),('it','Itália','Barroco, cinema e réquiem',20),('jp','Japão','Tambores, anime e games japoneses',350),('nr','Nórdico e ancestral','Frio, ritual e paisagem',200),('ca','Ásia Central e Mongólia','Canto gutural e cavalaria das estepes',35),('de','Alemanha e Áustria','Bach, Beethoven, Mozart, Wagner',45),('ru','Leste Europeu e Rússia','Sinfonias sombrias e dança de guerra',280),('uk','Reino Unido','Holst, Elgar, Purcell',130)]),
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
HUE={'tristeza':215,'saudade':35,'esperanca':130,'calma':175,'maravilha':275,'tensao':5,'solenidade':25,'alegria':50}
E={e['k']:e for e in d['emocoes']}
for nome,ks,sub in [('Dor e perda',['tristeza','saudade'],'luto e memória'),('Luz e conforto',['esperanca','calma','alegria'],'consolo, descanso e leveza'),('Mistério e grandeza',['maravilha','tensao','solenidade'],'o que impressiona ou inquieta')]:
    vistas['emocao'].append({'id':'ec-'+ks[0],'nome':nome,'sub':sub,'hue':HUE[ks[0]],'grupos':[{'id':'e-'+k,'nome':E[k]['nome'],'sub':E[k]['sub'],'tags':[],'hue':HUE[k],'keys':E[k]['faixas']} for k in ks]})
for nome,gs in CAT_T:
    vistas['tema'].append({'id':'tc-'+gs[0][0],'nome':nome,'sub':'','hue':gs[0][3],'grupos':[{'id':'t-'+i,'nome':n,'sub':s,'tags':[],'hue':h,'keys':keys_t(i)} for i,n,s,h in gs]})
# pastas pré-configuradas
def cena(c,n): return [t['k'] for t in F if t['cena']==c and not t.get('voc')][:n]
mansao=[t['k'] for t in F if has(t,'Une vie à peindre','Une vie à t','Lost Voice','Poème d','Our Painted Family','“Verso”')]
presets=[{'id':'p-cidade1','nome':'Cidade 1','keys':cena('LMM',6)+cena('RMF',3)},
 {'id':'p-inimigo1','nome':'Inimigo 1','keys':cena('RGM',6)+cena('RGF',3)},
 {'id':'p-floresta','nome':'Floresta','keys':cena('LMF',6)+cena('RMM',3)},
 {'id':'p-mansao','nome':'Mansão (Expedition 33)','keys':mansao}]
out={'versao':3,'faixas':F,'vistas':vistas,'presets':presets,'legado':d['legado']}
json.dump(out,open('musicas.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(F),sum(1 for t in F if t.get('voc')),'vocais;',{i:len(keys_t(i)) for i in TEMAS}); print([ (p['nome'],len(p['keys'])) for p in presets]); print([byk[k]['nome'] for k in mansao])
