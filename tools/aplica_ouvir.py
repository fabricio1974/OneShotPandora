#!/usr/bin/env python3
"""Aplica a conferência de links (dez/2026) sobre musicas.json e ambientes.json.
Idempotente. Chaves (k) não mudam, só a lista de vídeos. Rode depois dos build_*.py."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent / 'musicrpg' / 'catalogo'
MAU = set("13ODUyBxIRg 1HYqPqomK-s 1cAKKKpnGoU 1wZnq7S3LPg 2yvVn9PAS8E 4qcSPwMyFRQ A6QP0YBY1aU BAtLdmalqhg DDV-DX2wQwY DcH3NMvXFI8 H0L0RvADHz8 KE3R8vsxut4 KylMqxLzNGo LARDVXh757w NEbllP2KKWE O_Wt6man7vk OjpG8yElRN0 P-FjnA22FNI PCYLMpKKt-A ULzsbJPCXuE YM3jPUK278I cDG9g62nOlw eDfp0wEa5EA es9MQweZzvc gdpEnkcT7Io j-Cy4DqZelo kKPcytAG_7s p-ijCe1xRWQ q0zhnNh4D9k q7f8SZVBZQg rlAZfQZhpNE x9nTTU-pMX8 xaWglMNo1ro xfHLvHhaA2E".split())
# k -> novo vídeo principal (todos conferidos no YouTube: status OK e embedável)
TROCA = {
 '_Kvv_tNaXC0':'NLErTLjep7M','YvmyEY9N4j4':'CMV850rhcQM','1wZnq7S3LPg':'Mg9qeDZnVW4','60mRj_9Rybc':'oV5UKScdHUU',
 'es9MQweZzvc':'Xdk-CGYqlG8','OjpG8yElRN0':'Be4oQrfOKKA','LARDVXh757w':'f7ijtDZUfSI','b9lMREucSGg':'CL_3mlOPnGI',
 'mNFD6igIhDw':'9ydC2pUQpNQ','Cl7SlhXnkJg':'PXF4YjekiNU','IMUskzgFGN8':'cFtB0YuQOtg','iXk35ubUgY8':'bvnAAgdgltQ',
 'BAtLdmalqhg':'0FqSkUuyF58','CkL1hdL40i0':'3YdZYYZ11Wg','T1ygjowGaPo':'PPskYVBqdNw','x9nTTU-pMX8':'vl91FrIMGHI',
 'p-ijCe1xRWQ':'Dy3cnSKtgcA','cDG9g62nOlw':'qGsds6rmZGE','CcZw2yeKZho':'NshsrZO_k4Y','DcH3NMvXFI8':'KdbrEaTDLwY',
 'P-FjnA22FNI':'fS4J4PAHgnA','clZ9t9zDcfc':'efkb0sFlu3I','nn2_wIKW4wY':'RL69holjacc','FLUQ7REEHII':'Q-kw9X7Glbo',
 '3bgxx3MnOTc':'XM1CqAUHKy8','xfHLvHhaA2E':'i3Q8h-fDfEI','nWqI45o-7Y0':'XkGdhRYYvrA',
 'YgLzytpL6_g':'4vIQON2fDWM','6Ec2KRVHpQ8':'8LISkSH6SyY','q7f8SZVBZQg':'yKAFQP0c_m0','DDV-DX2wQwY':'beOw8MEojQ4',
}
NOME = {'DcH3NMvXFI8':'Manolis Hiotis — “Taksimi” (bouzouki)', 'P-FjnA22FNI':'Pixinguinha — “Cochichando” (Jacob do Bandolim)'}
VOC = ['XVIVOoeocMY','STNAvpNtGF0','k3PqqcmWYas','oK3J0xI_KaY']          # voc=1 por precaução
MD_C = ['iXk35ubUgY8','oEtmFgonY3E']                                       # temas de chefe
AVISO = {
 '4-D3wYNR8DM':'o vídeo é o álbum inteiro (42 min), não a faixa',
 'Ep0_KTp8ofU':'o vídeo é uma coletânea longa (78 min)',
 'rQphif7Lh8E':'o vídeo é o álbum inteiro (53 min)',
 'zUMlhtoGTzY':'o vídeo é a obra inteira (70 min)',
 '4s741gfV79k':'vídeo curto (76 s), de canal não oficial',
 'F4kH-usK3hg':'faixa curta (58 s)',
 '52iOdAVU4C8':'versão longa (17 min); intérprete não conferido',
 'y3Nz87N1Cds':'pode ter coro; não conferido de ouvido',
 'h6cMS165MZQ':'mix de fã de várias faixas',
 'ks03fM48Pcc':'só 61 s; multidão próxima, não distante',
 '3S1_mb0cRhg':'compilação de 10 h; pode misturar sons',
 '-L9YokiUoTQ':'re-upload de terceiro do Tabletop Audio',
 '0GCSMvtuUyU':'tem vozes de piratas',
 'n4xnCuMkm-w':'tem buzina de nevoeiro (anacrônica)',
 'I-nsSqg17ZE':'só lava, sem forja',
 '1a6VgkE7Sjw':'pode ter canto; não conferido',
 'DDV-DX2wQwY':'sem tempestade; só o navio rangendo',
}
def novos(t, k, vs):
    vs = [v for v in (vs or [k])]
    p = TROCA.get(k)
    if p:
        vs = [p] + [v for v in vs if v != p]
    bons = [v for v in vs if v not in MAU]
    return bons or vs
m = json.load(open(R/'musicas.json', encoding='utf-8'))
for f in m['faixas']:
    k = f['k']; f['videos'] = novos(f, k, f.get('videos'))
    if k in NOME: f['nome'] = NOME[k]
    if k in VOC: f['voc'] = 1
    if k in MD_C: f['md'] = 'c'
    if k in AVISO and not f.get('aviso'): f['aviso'] = AVISO[k]
json.dump(m, open(R/'musicas.json','w',encoding='utf-8'), ensure_ascii=False, separators=(',',':'))
a = json.load(open(R/'ambientes.json', encoding='utf-8'))
BLIZ = {'Neve':'sGkh1W5cbH4','Vento':'mtmB30Prqvs'}
for g in a['grupos']:
    for f in g['faixas']:
        k = f['k']; vs = f.get('videos') or [k]
        if k == 'rlAZfQZhpNE':
            p = BLIZ['Vento'] if 'ento' in g['nome'] or 'ontanha' in g['nome'] else BLIZ['Neve']
            vs = [p]
        else:
            vs = novos(f, k, vs)
        f['videos'] = vs
        if k in AVISO: f['aviso'] = AVISO[k]
json.dump(a, open(R/'ambientes.json','w',encoding='utf-8'), ensure_ascii=False, separators=(',',':'))
# relatório
sem = [f['nome'] for f in m['faixas'] if f['videos'][0] in MAU]
print('faixas com vídeo principal ainda ruim:', sem)
