# Curadoria de AMBIENTES (rodada 2) — briefing comum

Objetivo: achar, no YouTube, faixas de AMBIENTE para mesa de RPG (loops longos, sem música, sem voz, sem anúncios no meio).
Regras duras:
1. NUNCA invente IDs. Só use IDs de 11 caracteres que apareceram numa URL real (youtube.com/watch?v=..., youtu.be/...) vinda de WebSearch/WebFetch.
2. Confirme cada ID via https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=ID&format=json (WebFetch). Se falhar (404/401 = removido ou embed desligado), descarte.
3. Prefira 1h+ (ideal 3h-10h), "no music", "no talking", "loop". Descarte: música dominante, narração, "relaxing music", vídeos curtos < 20 min (exceto efeito pontual marcado como 'curto').
4. Você NÃO ouve áudio. Marque conf="confirmado" só quando título/canal/descrição dizem "no music" explicitamente; senão "provavel" e escreva o risco em "aviso".
5. 3 a 6 faixas por grupo (alternativas diferentes: canais distintos, estilos distintos). Mínimo 2.
6. Saída: arquivo JSON em /home/claude/oneshotpandora/tools/curadoria/amb_r2_<LETRA>.json no formato:
{"grupos":[{"id":"slug-curto","nome":"Nome em português","fam":"familia","tags":["sinonimos","em pt e en"],"faixas":[{"k":"ID11","nome":"título limpo","canal":"canal","dur":"3:00:00","conf":"confirmado|provavel","aviso":"..."}]}]}
7. Nomes dos grupos em português do Brasil, com "/" para variantes (ex.: "Taverna cheia"). Evite repetir os grupos já existentes (lista abaixo), mas faixas NOVAS para eles podem ir em "extra_existentes":[{"nome_grupo":"Chuva","faixas":[...]}].
8. Ao final responda só com: caminho do arquivo, nº de grupos, nº de faixas, e quantas ficaram "provavel".

Grupos já existentes: Biblioteca silenciosa, Campo de batalha distante, Castelo/salão de pedra, Caverna/masmorra gotejando, Chuva, Cidade/mercado medieval, Cripta/cemitério, Deserto/vento, Floresta à noite, Floresta de dia, Fogueira, Mar/porto, Navio rangendo, Neve/frio, Pântano, Taverna cheia, Tempestade com trovões, Vento em montanha, Vila à noite, Vulcão/forja.
