#!/usr/bin/env python3
"""Converte e organiza os efeitos sonoros CC0 do Music RPG.

Entrada  (pastas já extraídas):
  --pacotes  pasta com uma subpasta por pacote baixado (sword_-_starninjas, kenney_rpg-audio, ...)
  --freesound  pasta sons_cc0 (MP3 + sons.json gerados por baixar_cc0.py)
Saída:
  <saida>/musicrpg/sons/fx/*.mp3         (efeitos curtos: mono, sem silêncio nas pontas, pico em cerca de -3 dB)
  <saida>/musicrpg/catalogo/efeitos.json (grupos = pads; cada grupo tem várias variações que sorteiam ao tocar)
Precisa do ffmpeg. Pode rodar de novo: apaga e refaz a pasta fx.
"""
import os, re, sys, json, glob, shutil, argparse, subprocess

# ---- grupos (pads) ---------------------------------------------------------------------------------------
# id: (nome, categoria)
G = {
 'espada-golpe':('Golpe de espada','Combate'), 'espada-choque':('Espadas se chocando','Combate'), 'espada-sacar':('Sacar a espada','Combate'),
 'espada-ar':('Espada cortando o ar','Combate'), 'faca':('Faca: sacar e cortar','Combate'), 'soco':('Soco','Combate'),
 'armadura':('Armadura e cota de malha','Combate'), 'placa':('Armadura de placa batendo','Combate'),
 'metal-leve':('Metal batendo (leve)','Impactos'), 'metal-medio':('Metal batendo (médio)','Impactos'), 'metal-pesado':('Metal batendo (pesado)','Impactos'),
 'madeira-impacto':('Madeira batendo','Impactos'), 'tabua':('Tábua batendo','Impactos'), 'vidro':('Vidro batendo e quebrando','Impactos'),
 'pancada':('Pancada abafada','Impactos'), 'lata':('Lata batendo','Impactos'), 'impacto-leve':('Impacto leve','Impactos'),
 'sino':('Sino pesado','Impactos'), 'picareta':('Picareta na rocha','Impactos'),
 'porta':('Porta abrindo e fechando','Portas e passagens'), 'rangido':('Rangido de madeira','Portas e passagens'), 'trinco':('Trinco, fecho e chave','Portas e passagens'),
 'passos-botas':('Passos (botas)','Passos'), 'passos-madeira':('Passos na madeira','Passos'), 'passos-pedra':('Passos na pedra','Passos'),
 'passos-grama':('Passos na grama','Passos'), 'passos-neve':('Passos na neve','Passos'), 'passos-tapete':('Passos no tapete','Passos'),
 'livro':('Livro (abrir, folhear, fechar)','Objetos'), 'tecido':('Tecido e cinto','Objetos'), 'couro':('Couro','Objetos'),
 'moedas':('Moedas','Objetos'), 'panela':('Panela de metal','Objetos'), 'contas':('Contas','Objetos'), 'metal-pequeno':('Metal tilintando','Objetos'), 'madeira-pequena':('Madeira pequena','Objetos'),
 'magia':('Magia','Magia e poções'), 'pocao':('Garrafa e poção borbulhando','Magia e poções'),
 'cr-besouro':('Besouro gigante','Criaturas'), 'cr-gigante':('Gigante','Criaturas'), 'cr-fera':('Fera gutural','Criaturas'), 'cr-ogro':('Ogro','Criaturas'),
 'cr-sombra':('Sombra','Criaturas'), 'cr-gosma':('Gosma','Criaturas'), 'cr-diversas':('Criaturas diversas','Criaturas'),
 'feitico-fogo':('Feitiço de fogo','Magia e poções'), 'feitico-gelo':('Feitiço de gelo','Magia e poções'), 'feitico-raio':('Feitiço de raio','Magia e poções'),
 'feitico-cura':('Cura e benção','Magia e poções'), 'feitico-sombrio':('Feitiço sombrio','Magia e poções'), 'feitico-vento':('Vento e água (magia)','Magia e poções'), 'feitico':('Feitiços diversos','Magia e poções'),
 'explosao':('Explosão','Impactos'), 'fogos':('Estouro e fogos de artifício','Impactos'),
 'rugido':('Rugidos e urros','Criaturas'), 'cr-grunhido':('Grunhidos e chiados','Criaturas'), 'cr-asas':('Asas e voo','Criaturas'), 'cr-mordida':('Mordida e ataque de criatura','Criaturas'),
 'golpe-escudo':('Golpe de escudo','Combate'), 'passos-cascalho':('Passos no cascalho e lama','Passos'),
 'trovao':('Trovão','Clima e natureza'), 'agua-respingo':('Água espirrando','Clima e natureza'), 'agua-bolhas':('Bolhas','Clima e natureza'),
 'quebra':('Coisas quebrando e caindo','Impactos'), 'pedra-quebra':('Pedra rachando e caindo','Impactos'), 'martelo':('Martelo e ferramentas','Objetos'), 'alarme':('Alarme e sirene','Objetos'),
 'besta':('Besta','Combate'), 'arco-flecha':('Arco e flecha','Combate'), 'morto-vivo':('Mortos-vivos','Criaturas'),
 'fs-chuva':('Chuva','Ambientes e sons longos'), 'fs-fogueira-de-acampamento':('Fogueira de acampamento','Ambientes e sons longos'),
 'vento':('Vento','Ambientes e sons longos'), 'agua-fluindo':('Água corrente e fervendo','Ambientes e sons longos'),
 'prato-vidro':('Vidro e pratos','Objetos'), 'sino-gongo':('Sinos e gongos','Objetos'), 'mola-batida':('Mola e batida (armadilha)','Objetos'),
}
AMB = {'fs-chuva', 'fs-fogueira-de-acampamento', 'vento', 'agua-fluindo'}   # grupos de sons longos (loop): entram como 'ambiente', sem cortar as pontas
# pacote -> lista de (regex no caminho relativo, grupo)
PACOTES = {
 'sword_-_starninjas': dict(autor='StarNinjas', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/20-sword-sound-effects-attacks-and-clashes', r=[(r'.', 'espada-golpe')]),
 'sword_clash_-_starninjas': dict(autor='StarNinjas', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/20-sword-sound-effects-attacks-and-clashes', r=[(r'.', 'espada-choque')]),
 'kenney_rpg-audio': dict(autor='Kenney (kenney.nl)', lic='CC0 (License.txt do pacote)', url='https://kenney.nl/assets/rpg-audio', r=[
   (r'book', 'livro'), (r'chop|knifeSlice|drawKnife', 'faca'), (r'cloth|beltHandle', 'tecido'), (r'creak', 'rangido'), (r'door', 'porta'),
   (r'Leather', 'couro'), (r'footstep', 'passos-botas'), (r'Coins', 'moedas'), (r'metalClick|metalLatch', 'trinco'), (r'metalPot', 'panela')]),
 'kenney_impact-sounds': dict(autor='Kenney (kenney.nl)', lic='CC0 (License.txt do pacote)', url='https://kenney.nl/assets/impact-sounds', r=[
   (r'footstep_carpet', 'passos-tapete'), (r'footstep_concrete', 'passos-pedra'), (r'footstep_grass', 'passos-grama'), (r'footstep_snow', 'passos-neve'), (r'footstep_wood', 'passos-madeira'),
   (r'impactBell', 'sino'), (r'impactGlass', 'vidro'), (r'impactMetal_light', 'metal-leve'), (r'impactMetal_medium', 'metal-medio'), (r'impactMetal_heavy', 'metal-pesado'),
   (r'impactMining', 'picareta'), (r'impactPlank', 'tabua'), (r'impactPlate', 'placa'), (r'impactPunch', 'soco'), (r'impactSoft', 'pancada'),
   (r'impactTin', 'lata'), (r'impactWood', 'madeira-impacto'), (r'impactGeneric', 'impacto-leve')]),
 'rpg_sound_pack': dict(autor='artisticdude (OpenGameArt)', lic='CC0 segundo a anotação da curadoria; CONFERIR na página', url='https://opengameart.org/content/rpg-sound-pack', aviso=True, r=[
   (r'battle/swing', 'espada-ar'), (r'battle/sword-unsheathe', 'espada-sacar'), (r'battle/(magic|spell)', 'magia'),
   (r'NPC/beetle', 'cr-besouro'), (r'NPC/giant', 'cr-gigante'), (r'NPC/gutteral', 'cr-fera'), (r'NPC/ogre', 'cr-ogro'), (r'NPC/shade', 'cr-sombra'), (r'NPC/slime', 'cr-gosma'), (r'NPC/misc', 'cr-diversas'),
   (r'inventory/(armor|chainmail)', 'armadura'), (r'inventory/beads', 'contas'), (r'inventory/(bottle|bubble)', 'pocao'), (r'inventory/cloth', 'tecido'),
   (r'inventory/coin', 'moedas'), (r'inventory/metal', 'metal-pequeno'), (r'inventory/wood', 'madeira-pequena'), (r'world/door', 'porta')]),
 'spell-sounds': dict(autor='Augmentality (OpenGameArt)', lic='OGA-BY 3.0 / CC0 (dá crédito ao autor)', url='https://opengameart.org/content/spell-sounds', r=[
   (r'fire|flame|burn|inferno', 'feitico-fogo'), (r'ice|frost|freez|cold', 'feitico-gelo'), (r'light|elec|thunder|zap|shock|bolt', 'feitico-raio'),
   (r'heal|cure|bless|holy|restor|buff', 'feitico-cura'), (r'dark|shadow|curse|death|necro|drain', 'feitico-sombrio'), (r'wind|water|air|gust|wave', 'feitico-vento'), (r'.', 'feitico')]),
 '80-cc0-rpg-sfx': dict(autor='rubberduck (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/80-cc0-rpg-sfx', r=[
   (r'spell_fire', 'feitico-fogo'), (r'spell', 'feitico'), (r'blade', 'espada-ar'), (r'book', 'livro'), (r'chain', 'armadura'),
   (r'creature_(roar|monster)', 'rugido'), (r'creature_(die|hurt)', 'cr-grunhido'), (r'creature_slime', 'cr-gosma'), (r'creature_misc', 'cr-diversas'),
   (r'item_coins', 'moedas'), (r'item_gem|^[^/]*/metal', 'metal-pequeno'), (r'item_stone|stones', 'impacto-leve'), (r'item_wood|/wood', 'madeira-pequena'), (r'/lock', 'trinco')]),
 '25-cc0-bang-firework': dict(autor='OpenGameArt (conferir autor na página)', lic='licença em branco na página; CONFERIR', url='https://opengameart.org/content/25-cc0-bang-firework-sfx', aviso=True, r=[(r'bang|cannon', 'explosao'), (r'fw', 'fogos')]),
 '80-cc0-creature-sfx': dict(autor='rubberduck (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/80-cc0-creature-sfx', r=[
   (r'roar|scream|howl|troll', 'rugido'), (r'grunt|hurt|bark|burp|cough|spit|breath|snore', 'cr-grunhido'), (r'monster|alien|bug|burble|eat|misc|weird|nose|ooh', 'cr-diversas')]),
 '100-cc0-sfx': dict(autor='rubberduck (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/100-cc0-sfx', r=[
   (r'key_|lock', 'trinco'), (r'/door|door_', 'porta'), (r'glass|dishes|pot', 'prato-vidro'), (r'bell|gong', 'sino-gongo'), (r'spring|slam', 'mola-batida'),
   (r'explosion', 'explosao'), (r'/hit|metal', 'impacto-leve'), (r'wooden', 'madeira-impacto')]),
 'door-open-door-close-set': dict(autor='qubodup (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/door-open-door-close-set', r=[(r'.', 'porta')]),
 'door-lock-sounds': dict(autor='Cough-E (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/door-lock-sounds', r=[(r'.', 'trinco')]),
 'medieval-weapon-impacts': dict(autor='StillNorthMedia / FreeFirearmsSFX (OpenGameArt)', lic='CC0 declarado no texto da página (campo de licença em branco); CONFERIR', url='https://opengameart.org/content/medieval-sound-effects-weapon-impacts', aviso=True, r=[
   (r'shield', 'golpe-escudo'), (r'clash|parry|block|sword|blade', 'espada-choque'), (r'.', 'espada-golpe')]),
 'steps-wood-stone-leaves-gravel-mud': dict(autor='OpenGameArt (conferir autor na página)', lic='CC0 segundo a coleção CC0 Sounds Library; CONFERIR', url='https://opengameart.org/content/different-steps-on-wood-stone-leaves-gravel-and-mud', aviso=True, r=[
   (r'wood', 'passos-madeira'), (r'stone|rock', 'passos-pedra'), (r'leaf|leaves|grass', 'passos-grama'), (r'gravel|mud', 'passos-cascalho'), (r'.', 'passos-botas')]),
 'trovoes-recortados': dict(autor='Bansemer (Freesound 647422) e WuxiaScrub (OpenGameArt rain-long-thunder), recortados em trovões separados', lic='CC0 (as duas fontes)', url='https://opengameart.org/content/rain-long-thunder', r=[(r'.', 'trovao')]),
 'rain-long-thunder': dict(autor='WuxiaScrub (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/rain-long-thunder', r=[(r'thunder|trov', 'trovao'), (r'rain|chuva', 'fs-chuva'), (r'.', 'trovao')]),
 'rain-loopable': dict(autor='OpenGameArt (ver página)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/rain-loopable', r=[(r'.', 'fs-chuva')]),
 'rain-on-window-loop': dict(autor='OpenGameArt (ver página)', lic='CC0 (uma das licenças da página)', url='https://opengameart.org/content/rain-on-window-loop', r=[(r'.', 'fs-chuva')]),
 '40-cc0-water-splash-slime': dict(autor='rubberduck (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/40-cc0-water-splash-slime-sfx', r=[
   (r'slime', 'cr-gosma'), (r'bubble', 'agua-bolhas'), (r'splash', 'agua-respingo'), (r'rain', 'fs-chuva'), (r'loop|water', 'agua-fluindo'), (r'.', 'agua-respingo')]),
 '75-cc0-breaking-falling-hit': dict(autor='rubberduck (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/75-cc0-breaking-falling-hit-sfx', r=[
   (r'glass', 'vidro'), (r'rock|stone', 'pedra-quebra'), (r'.', 'quebra')]),
 '30-cc0-sfx-loops': dict(autor='rubberduck (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/30-cc0-sfx-loops', r=[
   (r'rain', 'fs-chuva'), (r'water|flow|boil', 'agua-fluindo'), (r'alarm', 'alarme')]),
 '100-cc0-metal-and-wood': dict(autor='rubberduck (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/100-cc0-metal-and-wood-sfx', r=[
   (r'door', 'porta'), (r'key|lock', 'trinco'), (r'hammer|tool', 'martelo'), (r'break|crack|fall', 'quebra'), (r'squeak', 'rangido'), (r'metal', 'metal-medio'), (r'wood', 'madeira-impacto')]),
 'fireplace-sound-loop': dict(autor='PagDev (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/fireplace-sound-loop', r=[(r'.', 'fs-fogueira-de-acampamento')]),
 'fire-crackling': dict(autor='AntumDeluge (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/fire-crackling', r=[(r'.', 'fs-fogueira-de-acampamento')]),
 'fire-staff-sound-effects': dict(autor='LEGIT Audio (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/fire-staff-sound-effects', r=[(r'.', 'feitico-fogo')]),
 'wind': dict(autor='IgnasD (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/wind', r=[(r'.', 'vento')]),
 'wind1': dict(autor='Luke.RUSTLTD (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/wind1', r=[(r'.', 'vento')]),
 'wind-whoosh-loop': dict(autor='SketchMan3 (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/wind-whoosh-loop', r=[(r'.', 'vento')]),
 'short-wind-sound': dict(autor='remaxim (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/short-wind-sound', r=[(r'.', 'vento')]),
 'medieval-weapon-textures': dict(autor='StillNorthMedia (OpenGameArt)', lic='CC0 declarado no texto da página; CONFERIR', url='https://opengameart.org/content/medieval-sound-effects-weapon-textures', aviso=True, r=[
   (r'crossbow', 'besta'), (r'arrow|bow|nock|fletch|recurve|scythian', 'arco-flecha'), (r'draw|sheath', 'espada-sacar'), (r'swing|woosh|swoosh', 'espada-ar')]),
 'zombies-sound-pack': dict(autor='artisticdude (OpenGameArt)', lic='CC0 (página do OpenGameArt)', url='https://opengameart.org/content/zombies-sound-pack', r=[(r'.', 'morto-vivo')]),
}
# categorias da lista CC0 do Freesound -> (id do grupo, nome, categoria)  [as que não estão aqui viram grupo próprio]
FS_MAP = {
 'Espadas se chocando':'espada-choque', 'Porta madeira/ferro/portao':'porta', 'Chave na fechadura':'trinco', 'Passos pedra':'passos-pedra',
 'Pocao borbulhando':'pocao', 'Sino / gongo':'sino', 'Magia (varias)':'magia', 'Magia raio':'magia',
}
# nome de exibição e categoria dos grupos que só existem no Freesound
FS_NOMES = {
 'Flecha': ('Flecha cortando o ar', 'Combate'), 'Lobo uivando': ('Lobo uivando', 'Criaturas'), 'Cavalo': ('Cavalo relinchando', 'Criaturas'),
 'Rugido de dragao / monstro': ('Rugido de dragão', 'Criaturas'), 'Bau abrindo': ('Baú abrindo', 'Objetos'), 'Pergaminho': ('Pergaminho desenrolando', 'Objetos'),
 'Explosao': ('Explosão', 'Impactos'), 'Desmoronamento': ('Desmoronamento de pedras', 'Impactos'), 'Magia cura': ('Magia de cura', 'Magia e poções'),
 'Magia fogo': ('Magia de fogo', 'Magia e poções'), 'Passos cascalho/lama': ('Passos no cascalho', 'Passos'), 'Passos neve': ('Passos na neve (longo)', 'Passos'),
}

def slug(t): return re.sub(r'[^a-z0-9]+', '-', re.sub(r'[áàâãä]', 'a', re.sub(r'[éèêë]', 'e', re.sub(r'[íì]', 'i', re.sub(r'[óòôõ]', 'o', re.sub(r'[úù]', 'u', t.lower().replace('ç', 'c'))))))).strip('-')

def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def pico(path):
    r = sh(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'volumedetect', '-f', 'null', '-'])
    m = re.search(r'max_volume:\s*(-?[\d.]+) dB', r.stderr)
    return float(m.group(1)) if m else 0.0

def garante_pico(cmd_com_ganho_extra, dst):
    """O MP3 pode estourar o pico do limitador (transientes). Enquanto passar de -1 dB, recodifica com 3 dB a menos (até 5 vezes)."""
    extra = 0.0
    for _ in range(5):
        if pico(dst) <= -1.0: break
        extra -= 3.0; sh(cmd_com_ganho_extra(extra))
    return pico(dst)

def converte(src, dst):
    """mono, tira silêncio das pontas, normaliza o pico (cerca de -3 dB após o MP3), MP3 VBR."""
    trim = 'silenceremove=start_periods=1:start_threshold=-50dB'
    f0 = f'{trim},areverse,{trim},areverse'
    r = sh(['ffmpeg', '-hide_banner', '-nostats', '-i', src, '-ac', '1', '-af', f0 + ',volumedetect', '-f', 'null', '-'])
    m = re.search(r'max_volume:\s*(-?[\d.]+) dB', r.stderr)
    ganho = max(-6.0, min(24.0, -4.5 - float(m.group(1)))) if m else 0.0
    r = sh(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', src, '-ac', '1', '-ar', '44100', '-af', f0 + f',volume={ganho:.2f}dB,alimiter=limit=0.6:level=disabled', '-c:a', 'libmp3lame', '-q:a', '5', dst])
    if r.returncode or not os.path.exists(dst) or os.path.getsize(dst) < 500: return None
    garante_pico(lambda ex: ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', src, '-ac', '1', '-ar', '44100', '-af', f0 + f',volume={ganho + ex:.2f}dB,alimiter=limit=0.6:level=disabled', '-c:a', 'libmp3lame', '-q:a', '5', dst], dst)
    d = sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dst]).stdout.strip()
    return round(float(d), 2) if d else None

def converte_amb(src, dst):
    """som longo/loop: nivela pelo volume médio, mono, sem cortar as pontas (não quebra o loop)."""
    r0 = sh(['ffmpeg', '-hide_banner', '-nostats', '-i', src, '-ac', '1', '-af', 'volumedetect', '-f', 'null', '-'])
    mm = re.search(r'mean_volume:\s*(-?[\d.]+) dB', r0.stderr)
    ganho = max(-10.0, min(16.0, -24.0 - float(mm.group(1)))) if mm else 0.0
    mk = lambda g: ['ffmpeg', '-y', '-v', 'error', '-i', src, '-ac', '1', '-ar', '44100', '-af', f'volume={g:.2f}dB,alimiter=limit=0.7:level=disabled', '-c:a', 'libmp3lame', '-q:a', '5', dst]
    if sh(mk(ganho)).returncode or not os.path.exists(dst) or os.path.getsize(dst) < 500: return None
    garante_pico(lambda ex: mk(ganho + ex), dst)
    d = sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', dst]).stdout.strip()
    return round(float(d), 2) if d else None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--pacotes', required=True); ap.add_argument('--freesound'); ap.add_argument('--saida', required=True); ap.add_argument('--acrescentar', action='store_true', help='mantém o que já está no site e só adiciona pacotes novos (não apaga nada)')
    a = ap.parse_args()
    fx = os.path.join(a.saida, 'musicrpg', 'sons', 'fx'); arq_cat = os.path.join(a.saida, 'musicrpg', 'catalogo', 'efeitos.json')
    grupos, fontes, falhas, sem_regra, ignorados_fs = {}, {}, [], [], []
    if a.acrescentar and os.path.exists(arq_cat):
        antigo = json.load(open(arq_cat, encoding='utf-8')); grupos = {g['id']: g for g in antigo['grupos']}; fontes = dict(antigo['fontes']); os.makedirs(fx, exist_ok=True)
    else:
        a.acrescentar = False; shutil.rmtree(fx, ignore_errors=True); os.makedirs(fx)
    def add(gid, nome, cat, tipo, arq, dur, fonte, extra=None):
        g = grupos.setdefault(gid, {'id': gid, 'nome': nome, 'cat': cat, 'tipo': tipo, 'v': []})
        v = {'a': arq, 'd': dur, 'f': fonte}; v.update(extra or {}); g['v'].append(v)
    cont = {}   # contador por grupo, global (dois pacotes podem alimentar o mesmo grupo)
    for gid_, g_ in grupos.items():
        nums = [int(m_.group(1)) for v_ in g_['v'] for m_ in [re.search(r'-(\d+)\.mp3$', v_['a'])] if m_ and not v_['a'].startswith('fs-')]
        cont[gid_] = max(nums) if nums else 0
    for pk, cfg in PACOTES.items():
        if a.acrescentar and pk in fontes: continue   # já está no site
        base = os.path.join(a.pacotes, pk); fontes[pk] = {k: cfg[k] for k in ('autor', 'lic', 'url') if k in cfg}
        if cfg.get('aviso'): fontes[pk]['conferir'] = True
        arqs = sorted(p for p in glob.glob(base + '/**/*', recursive=True) if re.search(r'\.(ogg|wav|mp3)$', p, re.I) and '__MACOSX' not in p)
        _v = {}   # mesmo nome em formatos diferentes (ex.: .ogg e .wav): fica só um (prefere wav)
        for p_ in arqs: k_ = os.path.splitext(p_)[0].lower(); _v[k_] = p_ if (k_ not in _v or p_.lower().endswith('.wav')) else _v[k_]
        arqs = sorted(_v.values())
        if not arqs: print('AVISO: pacote vazio ou ausente:', pk); fontes.pop(pk, None); continue
        for p in arqs:
            rel = os.path.relpath(p, base).replace('\\', '/')
            gid = next((g for rx, g in cfg['r'] if re.search(rx, rel)), None)
            if not gid: sem_regra.append(pk + '/' + rel); continue
            cont[gid] = cont.get(gid, 0) + 1
            amb = gid in AMB; nome_arq = f'{gid}-{cont[gid]:02d}.mp3'; dst_ = os.path.join(fx, nome_arq)
            dur = converte_amb(p, dst_) if amb else converte(p, dst_)
            if dur is None: falhas.append(pk + '/' + rel); continue
            add(gid, G[gid][0], G[gid][1], 'ambiente' if amb else 'efeito', nome_arq, dur, pk)
    if a.freesound and not a.acrescentar and os.path.exists(os.path.join(a.freesound, 'sons.json')):
        man = json.load(open(os.path.join(a.freesound, 'sons.json'), encoding='utf-8'))
        for sid, m in man.items():
            p = os.path.join(a.freesound, m['arquivo'])
            if not os.path.exists(p): continue
            gid = FS_MAP.get(m['cat']) or 'fs-' + slug(m['cat'])
            if gid in G: nome, cat = G[gid]
            elif m['cat'] in FS_NOMES: nome, cat = FS_NOMES[m['cat']]
            else: nome, cat = m['cat'], 'Ambientes e sons longos' if m['sub'] == 'ambiente' else 'Outros efeitos'
            amb = m['sub'] == 'ambiente'
            if not amb and m['dur'] > 15: ignorados_fs.append(sid + ' (efeito longo demais: %.0fs)' % m['dur']); continue
            nome_arq = f'fs-{sid}.mp3'; dst = os.path.join(fx, nome_arq)
            if amb:   # ambiente: nivela pelo volume médio (sem cortar as pontas, para não quebrar o loop), mono, limita o pico
                r0 = sh(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-ac', '1', '-af', 'volumedetect', '-f', 'null', '-'])
                mm = re.search(r'mean_volume:\s*(-?[\d.]+) dB', r0.stderr)
                ganho = max(-10.0, min(16.0, -24.0 - float(mm.group(1)))) if mm else 0.0
                r = sh(['ffmpeg', '-y', '-v', 'error', '-i', p, '-ac', '1', '-ar', '44100', '-af', f'volume={ganho:.2f}dB,alimiter=limit=0.7:level=disabled', '-c:a', 'libmp3lame', '-q:a', '5', dst])
                dur = m['dur'] if r.returncode == 0 else None
                if dur: garante_pico(lambda ex: ['ffmpeg', '-y', '-v', 'error', '-i', p, '-ac', '1', '-ar', '44100', '-af', f'volume={ganho + ex:.2f}dB,alimiter=limit=0.7:level=disabled', '-c:a', 'libmp3lame', '-q:a', '5', dst], dst)
            else: dur = converte(p, dst)
            if dur is None: falhas.append('fs-' + sid); continue
            fontes['fs-' + sid] = {'autor': m['autor'], 'lic': m['licenca'], 'url': m['url'], 'nome': m['nome']}
            add(gid, nome, cat, 'ambiente' if amb else 'efeito', nome_arq, dur, 'fs-' + sid)
    ordem = ['Combate', 'Criaturas', 'Portas e passagens', 'Passos', 'Objetos', 'Impactos', 'Clima e natureza', 'Magia e poções', 'Outros efeitos', 'Ambientes e sons longos']
    L = sorted(grupos.values(), key=lambda g: (ordem.index(g['cat']) if g['cat'] in ordem else 99, g['nome']))
    cat = {'versao': 1, 'grupos': L, 'fontes': fontes}
    os.makedirs(os.path.join(a.saida, 'musicrpg', 'catalogo'), exist_ok=True)
    json.dump(cat, open(os.path.join(a.saida, 'musicrpg', 'catalogo', 'efeitos.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    tam = sum(os.path.getsize(os.path.join(fx, f)) for f in os.listdir(fx))
    print(f'{len(L)} grupos, {sum(len(g["v"]) for g in L)} arquivos, {tam/1e6:.1f} MB')
    for g in L: print(f'  {g["cat"][:18]:18} {g["nome"][:42]:42} {len(g["v"])}')
    if ignorados_fs: print('Freesound ignorados:', ignorados_fs)
    if sem_regra: print('sem regra (ignorados):', len(sem_regra), sem_regra[:6])
    if falhas: print('FALHAS de conversão:', falhas)

if __name__ == '__main__':
    main()
