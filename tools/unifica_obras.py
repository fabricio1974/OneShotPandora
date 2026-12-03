#!/usr/bin/env python3
"""Unifica grupos de obras (t-* e cb-o-*) em 3 categorias (Jogos, Animes, Filmes e séries) com um grupo por obra. Idempotente."""
import json, pathlib, re, unicodedata, hashlib, sys
R = pathlib.Path(__file__).resolve().parent.parent/'musicrpg'/'catalogo'
m = json.load(open(R/'musicas.json', encoding='utf-8')); tema = m['vistas']['tema']
def norm(t): return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]+', ' ', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode())).strip()
def slug(t): return re.sub(r'\s+', '-', norm(t))[:30]
# (nome canônico, tipo, regex sobre nome normalizado)
CANON = [(n, t, r) for t, lst in (
 ('j', [('Final Fantasy', r'^final fantasy'), ("Dark Souls e Demon's Souls", r'^(dark souls|demon s souls)'), ('Elden Ring', r'^elden ring'), ('Bloodborne', r'^bloodborne'), ('Sekiro', r'^sekiro'), ('The Witcher 3', r'^(the )?witcher'), ('Skyrim', r'^skyrim'), ("Baldur's Gate 3", r'^baldur'), ('Dragon Age', r'^dragon age'), ('Dragon Quest', r'^dragon quest'), ('Fire Emblem', r'^fire emblem'), ('Xenoblade', r'^xenoblade'), ('Persona', r'^persona'), ('Zelda', r'^zelda'), ('Monster Hunter', r'^monster hunter'), ('Diablo', r'^diablo'), ('World of Warcraft', r'^world of warcraft'), ('Guild Wars', r'^guild wars'), ('Divinity', r'^divinity'), ('Hades', r'^hades'), ('Hollow Knight', r'^hollow knight'), ('Castlevania (jogos)', r'^castlevania$'), ('Neverwinter Nights', r'^neverwinter'), ('Total War', r'^total war'), ('Pathfinder', r'^pathfinder'), ('Path of Exile', r'^path of exile'), ('Trails', r'^trails'), ('Metal Gear', r'^metal gear'), ('Mass Effect', r'^mass effect'), ('Halo', r'^halo'), ('NieR', r'^nier'), ('Chrono Trigger', r'^chrono'), ('Octopath Traveler', r'^octopath'), ('Pillars of Eternity', r'^pillars'), ('Icewind Dale', r'^icewind'), ('Planescape: Torment', r'^planescape'), ('Kingdom Hearts', r'^kingdom hearts'), ('God of War', r'^god of war'), ('Devil May Cry', r'^devil may cry'), ('Doom', r'^doom'), ('Cuphead', r'^cuphead'), ('Undertale e Deltarune', r'^(undertale|deltarune)'), ('Nioh', r'^nioh'), ('Lies of P', r'^lies of p'), ('Blasphemous', r'^blasphemous'), ('Salt and Sanctuary e Dead Cells', r'^(salt and sanctuary|dead cells)'), ('Black Myth: Wukong', r'^black myth'), ('Mount & Blade', r'^mount'), ('Age of Empires', r'^age of empires'), ('Warhammer', r'^warhammer'), ('Slay the Spire', r'^slay the spire'), ('Darkest Dungeon', r'^darkest dungeon'), ("Dragon's Dogma", r'^dragon s dogma'), ('Tales of', r'^tales of'), ('Ys', r'^ys$'), ('Kirby', r'^kirby'), ('Mortal Kombat', r'^mortal kombat'), ('Banjo-Kazooie', r'^banjo')]),
 ('a', [('Attack on Titan', r'^attack on titan'), ('Frieren', r'^(sousou no )?frieren'), ('Vinland Saga', r'^vinland'), ('Princesa Mononoke', r'^princesa mononoke'), ('A Viagem de Chihiro', r'^a viagem de chihiro'), ('Cowboy Bebop', r'^cowboy bebop'), ('Trigun', r'^trigun'), ('Berserk', r'^berserk'), ('Demon Slayer', r'^demon slayer'), ('Jujutsu Kaisen', r'^jujutsu'), ('Naruto', r'^naruto'), ('Bleach', r'^bleach'), ('Hunter x Hunter', r'^hunter x hunter'), ('One Piece', r'^one piece'), ('Dragon Ball', r'^dragon ball'), ('Dororo', r'^dororo'), ('Made in Abyss', r'^made in abyss'), ('Avatar: A Lenda de Aang', r'^avatar a lenda de aang'), ('A Lenda de Korra', r'^(avatar a lenda de korra|a lenda de korra)'), ('Fate', r'^fate'), ('Overlord', r'^overlord'), ('Re:Zero', r'^re zero'), ('Black Clover', r'^black clover'), ('Fire Force', r'^fire force'), ('Seven Deadly Sins', r'^seven deadly'), ('Goblin Slayer', r'^goblin slayer'), ('Mushoku Tensei', r'^mushoku'), ('Solo Leveling', r'^solo leveling'), ('Dungeon Meshi', r'^dungeon meshi'), ('Record of Ragnarok', r'^(record of|shuumatsu)'), ('Mob Psycho 100', r'^mob psycho'), ('One Punch Man', r'^one punch'), ('Gurren Lagann', r'^gurren'), ('Sword Art Online', r'^sword art'), ('JoJo', r'^jojo'), ('Rurouni Kenshin', r'^rurouni'), ('Claymore', r'^claymore'), ('Kingdom (anime)', r'^kingdom$'), ('Madoka Magica', r'^madoka'), ('Monster', r'^monster$'), ('The Promised Neverland', r'^the promised'), ('Ousama Ranking', r'^ousama'), ('Your Lie in April', r'^your lie'), ('Fullmetal Alchemist', r'^fullmetal'), ('Castlevania (Netflix)', r'^castlevania netflix')]),
 ('f', [('O Senhor dos Anéis', r'^o senhor dos aneis'), ('O Hobbit', r'^o hobbit'), ('Rings of Power', r'^rings of power'), ('Game of Thrones', r'^game of thrones'), ('House of the Dragon', r'^house of the dragon'), ('Gladiador', r'^gladiador'), ('Tróia', r'^troia'), ('Reino dos Céus', r'^(reino dos ceus|kingdom of heaven)'), ('Coração Valente', r'^coracao valente'), ('300', r'^300$'), ('Beowulf', r'^beowulf'), ('Rei Arthur e Excalibur', r'^(rei arthur|excalibur)'), ('Vikings (série)', r'^vikings'), ('The Last Kingdom', r'^the last kingdom'), ('Harry Potter', r'^harry potter'), ('Star Wars', r'^star wars'), ('Marvel e Vingadores', r'^marvel'), ('Batman', r'^batman'), ('Duna', r'^duna'), ('Blade Runner 2049', r'^blade runner'), ('Matrix e Terminator', r'^(matrix|terminator)'), ('Mad Max', r'^mad max'), ('Pacific Rim', r'^pacific rim'), ('Avatar (Cameron)', r'^avatar$'), ('Piratas do Caribe', r'^piratas'), ('Indiana Jones', r'^indiana'), ('Conan', r'^conan'), ('Dragonheart', r'^dragonheart'), ('Arcane', r'^arcane'), ('The Dragon Prince', r'^the dragon prince'), ('The Legend of Vox Machina', r'^the legend of vox'), ('Kung Fu Panda', r'^kung fu'), ('Shadow and Bone', r'^shadow and bone'), ('The Wheel of Time', r'^wheel of time')])
) for n, r in lst]
TIPOS = {'j': ('tc-ob-jogos', 'Trilhas de jogos', 'Jogos elogiados pela trilha sonora', 150), 'a': ('tc-ob-animes', 'Trilhas de animes', 'Animes e animações', 330), 'f': ('tc-ob-filmes', 'Trilhas de filmes e séries', 'Cinema e TV', 40)}
src = []   # (grupo, categoria)
for c in tema:
    if c['id'] in ('tc-obras', 'tc-cb-obras') or c['id'] in [v[0] for v in TIPOS.values()]:
        for g in c['grupos']: src.append(g)
por = {}; sobra = []
for g in src:
    n = norm(g['nome'])
    for nome, t, rx in CANON:
        if re.search(rx, n.replace('castlevania netflix','castlevania netflix')): por.setdefault((nome, t), []).append(g); break
    else: sobra.append(g)
# sobra: classificar por tipo (j se conter palavras de jogo, senão f)
for g in sobra:
    por.setdefault((g['nome'], 'f' if re.search(r'^(the |o |a )', norm(g['nome'])) else 'j'), []).append(g)
cats = {t: {'id': v[0], 'nome': v[1], 'sub': v[2], 'hue': v[3], 'grupos': []} for t, v in TIPOS.items()}
for (nome, t), gs in por.items():
    keys = []
    for g in gs:
        for k in g['keys']:
            if k not in keys: keys.append(k)
    ids = [g['id'] for g in gs]; mant = next((i for i in ids if i.startswith('t-')), None)
    gid = mant or 'o-' + slug(nome); old = gs[0]
    cats[t]['grupos'].append({'id': gid, 'nome': nome if len(gs) > 1 or not mant else old['nome'], 'sub': old.get('sub', ''), 'tags': [], 'hue': old.get('hue', int(hashlib.md5(nome.encode()).hexdigest()[:4], 16) % 360), 'keys': keys})
for c in cats.values(): c['grupos'].sort(key=lambda g: g['nome'].lower())
novo = [c for c in tema if c['id'] not in ('tc-obras', 'tc-cb-obras') and c['id'] not in [v[0] for v in TIPOS.values()]]
tema[:] = [cats['j'], cats['a'], cats['f']] + novo
json.dump(m, open(R/'musicas.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
rel = sorted(((len(g['keys']), g['nome'], c['id']) for c in cats.values() for g in c['grupos']))
print('grupos', len(rel), 'abaixo de 20:', sum(1 for r in rel if r[0] < 20)); json.dump(rel, open('/tmp/cat_info/obras_cont.json', 'w'), ensure_ascii=False)
if '-v' in sys.argv: [print(r) for r in rel]
