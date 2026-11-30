# Music RPG — site de música e efeitos sonoros para mesa (pesquisa e estrutura)

Data: 30/11/2026. Status: **decisões tomadas, nada construído ainda.**
Local previsto: pasta `musicrpg/` no mesmo repositório do One-shot (vira `.../OneShotPandora/musicrpg/` no GitHub Pages).

## 0. Decisões já tomadas (30/11/2026)

1. **Motor:** loops com elementos aleatórios (modelo do Syrinscape).
2. **Sem áudio gerado por IA, por enquanto.** Só gravações reais com licença livre. Consequências: ver §3 e §4.
3. **Nome:** Music RPG.
4. **Perfis sem senha**, com o que cada pessoa escolhe (temática, música, cenário, mesa de hoje) salvo no banco. Ver §9.

## 1. O que os apps que já existem fazem

| App | Como organiza | O que vale copiar | O que evitar |
|---|---|---|---|
| **Syrinscape** (pago, US$ 12,99/mês) | *SoundSet* → *Moods* (cena: "taverna amigável") → *Elements* (camadas dentro da cena) + *OneShots* (botões avulsos). Cada Element sorteia amostras e as espalha no espaço 3D, então a cena nunca repete um padrão. O jogador entra pelo navegador sem conta. | **Cena = pilha de camadas** e **elementos aleatórios** (um gato miando de vez em quando, não um arquivo de 10 min). Desligar/ligar camadas e salvar a versão da mesa. | Motor Unity, assinatura, catálogo fechado. |
| **Tabletop Audio** (grátis) | 500+ ambiências de 10 min (80 h) e 30 *SoundPads* com 1.200+ sons divididos em categorias, com mistura em camadas e pads personalizados que se salvam e se compartilham por link. | **Pad personalizado salvo/compartilhável por link.** Busca por texto. | Os arquivos são CC BY-NC-ND (ver §3): **não podemos copiar para o nosso repositório.** |
| **RPG Sounds** (Steam) | Pad de SFX com 14 slots, atalho de teclado por som, **várias variações do mesmo SFX** (cada espadada soa diferente), playlists com intervalo. | Atalho por tecla, variações rotativas, "mesa de hoje" com poucos slots. | App de desktop. |
| **Moulinette** (módulo do Foundry) | Filtros e categorias sobre bibliotecas de terceiros, incluindo as do Tabletop Audio. | Filtro por categoria + busca. | Depende do Foundry. |

Quais SFX os mestres realmente usam: lista de fórum (taverna, cidade, vento, trovão/chuva, fogueira, batida na porta, porta rangendo, poção fervendo, uivo de lobo, rosnado de monstro, explosão, espada saindo da bainha) e o top 10 do blog da Syrinscape (taverna, floresta, rugido de batalha, masmorra sinistra, cidade, alto-mar, trilha de terror, magias, vinhetas de vitória, Wilhelm Scream). Isso orienta o catálogo da §4: **ambientes primeiro, estalos curtos depois.**

## 2. Onde achar áudio — e o que podemos guardar no repositório

O site é público (GitHub Pages), então qualquer arquivo no repositório está sendo redistribuído. Isso decide a licença.

| Fonte | Licença | Atribuição | Pode no repo público? | Veredito |
|---|---|---|---|---|
| **Kenney** (RPG Audio 50 sons, Impact, Interface…) e **OpenGameArt** filtrando CC0 | CC0 | não | **sim** | Base segura para foley simples (passos, couro, moedas, UI, golpes). |
| **Freesound**, só `license:"Creative Commons 0"` | CC0 | não | **sim** | Maior acervo; ~metade do site é CC0. |
| Freesound CC-BY | CC-BY | **sim** (crédito) | sim, com `CREDITOS.md` gerado | Só se o CC0 não tiver. Gerar crédito automático. |
| Freesound CC-BY-NC | não comercial | sim | evitar | Descartar. |
| **Sonniss GDC Bundle** (2026: 347 arquivos, 7,47 GB, WAV) | royalty-free comercial, sem atribuição | não | **ler a licença do bundle antes**; uso embutido em produto costuma ser permitido, arquivo cru em repo público pode contar como redistribuição | Excelente qualidade (gravações de campo). Usar só depois de ler a licença. |
| **Pixabay SFX** | licença Pixabay, uso livre sem crédito | não | zona cinzenta: proíbe distribuir o conteúdo como está | Só para escolher e baixar à mão sons pontuais; não confirmei API de áudio. |
| **Mixkit** | uso comercial permitido, crédito não obrigatório | não | idem, ler | Complemento. |
| **Tabletop Audio** | ambiências CC BY-NC-ND 4.0; SoundPads só no site deles | sim | **não** | Só **link externo** ("abrir no Tabletop Audio"), sem hospedar nem remixar (ND). |
| **Syrinscape** | comercial | — | não | Só referência de design. |

Observação: a API do Freesound é grátis só para uso não comercial, e o download do arquivo original exige OAuth2. Para a escala daqui (centenas de arquivos, uma vez), o caminho é um script **no seu PC** com a sua chave, que baixa o preview em MP3 e grava autor, link e licença no catálogo.

## 3. Gerar por IA (ADIADO: por decisão sua, nada de IA por enquanto)

| Opção | Custo / limite | Licença | Para quê |
|---|---|---|---|
| **ElevenLabs Sound Effects** (você já tem conta, chave e o pipeline `tools/gerar_audios.py`) | modelo `eleven_text_to_sound_v3`; **40 créditos por segundo** quando se define a duração, 200 por geração em duração automática; duração até 30 s pela documentação (a página de preços fala em 22 s; o seu script usa 20 s e funcionou) | o plano grátis exige atribuição; confira os termos do seu plano | Tudo que é fantasia e não existe em gravação: dragão, harpia, magias, fantasmas, ambientes de planos, loops sem emenda. |
| **Stable Audio Open / Stable Audio 3.0 Small** (rodar no seu PC) | até 47 s; grátis; exige placa de vídeo razoável | Community License: comercial livre até US$ 1 milhão de receita | Alternativa grátis para gerar em lote sem gastar crédito. Não testei a qualidade para este uso. |

Estimativa de créditos do ElevenLabs (conta feita aqui):

- 100 SFX de fantasia × 3 s: **12.000** créditos.
- 40 loops × 20 s: **32.000** créditos.
- Total do MVP: cerca de **44.000**; com 3 variações de cada SFX sobe para cerca de 68.000.
- Verifique quantos créditos o seu plano dá por mês antes de gerar.

Sem IA, o que muda:

- Loops sem emenda vêm de gravações CC0/CC-BY (o Freesound tem muitos marcados como loop). Onde faltar emenda, o script `tt_normalizar.py` faz um crossfade com o ffmpeg.
- Os elementos aleatórios (copo, risada, gota, corvo) usam SFX curtos, que existem de sobra em CC0.
- **Fantasia específica (dragão, harpia, magias, planos) vai ter menos opções e menos variação** do que teria com IA. O catálogo da §4 é a meta completa; a primeira versão deve ficar em torno de 150 SFX e 25 cenários. O resto entra quando a IA voltar ou quando acharmos gravações boas.
- **Os 60 efeitos e 31 ambientes que já estão em `audio/` foram gerados por IA (ElevenLabs).** Eu não os levo para o Music RPG; continuam só no One-shot.

## 4. Catálogo proposto (meta do MVP: ~250 SFX + ~40 cenários)

Nomes em português, etiquetas em português e inglês para a busca achar "thunder" e "trovão".

1. **Combate corpo a corpo:** espada saindo da bainha, choque de lâminas, golpe em carne, golpe em escudo, machado, martelo/maça, soco, crítico, golpe no ar (errou), armadura caindo, grito de morte.
2. **Distância:** arco (disparo e impacto), besta, flecha no alvo, funda, lança arremessada.
3. **Magia:** início de conjuração, bola de fogo, raio, gelo, cura/luz sagrada, necrótico/sombra, escudo arcano, contramagia, teletransporte, invisibilidade, encantamento, explosão arcana, portal.
4. **Criaturas:** rugido de dragão, uivo de lobo, rosnado, harpia, goblin, orc, esqueleto (ossos), zumbi, fantasma/lamento, aranha, rato, morcego, cavalo, corvo, lodo, mímico.
5. **Portas e mecanismos:** porta de madeira (ranger, bater, arrombar), portão de ferro, alavanca, fechadura sendo forçada, baú, armadilha (dardo, lâmina, fosso), passagem secreta de pedra, ponte levadiça, correntes.
6. **Foley e movimento:** passos (madeira, pedra, terra, neve, cascalho, lama, água), armadura andando, capa, corda, escalada, queda, mergulho, carroça, cavalgada.
7. **Social e cidade:** caneca, copos, moedas, risada, briga de taverna, sino de loja, mercado, aplausos, multidão, cochicho, dados rolando, pergaminho, página virando.
8. **Natureza e clima:** trovão, chuva, vento, tempestade, fogueira, água corrente, ondas, vento gelado, pântano, floresta à noite, pássaros, grilos, deserto.
9. **Vinhetas narrativas:** revelação, vitória, derrota, subir de nível, tesouro, perigo/aviso, sino dobrando, coração batendo, respiração, relógio, gongo de iniciativa, início e fim de combate, passagem de tempo, sonho/flashback.
10. **Ambientes em loop (cenários):** taverna, cidade medieval, mercado, porto e navio, floresta (dia e noite), caverna, masmorra, cripta, esgoto, castelo, templo, biblioteca arcana, laboratório de alquimista, acampamento, estrada, montanha, pântano, deserto, mar aberto, campo de batalha, Feywild, Sombral, Nove Infernos, Abismo, Plano Astral.

O que já existe em `audio/` e em `tools/prompts_audio.json` é do One-shot e é gerado por IA; o Music RPG começa limpo, só com fontes da §2. As músicas continuam vindo do YouTube (incorporadas, sem hospedar arquivo), como na aba Emoções, e isso não é IA.

## 5. Estrutura de dados (JSON no repositório, sem servidor)

```
musicrpg/
  index.html, tt.css, tt.js          # a interface
  catalogo/sfx.json                  # sons avulsos
  catalogo/ambientes.json            # loops (camadas)
  catalogo/cenarios.json             # cenas = camadas + elementos aleatórios + música
  catalogo/emocoes.json              # as mesmas emoções da aba do One-shot
  perfil.js                          # entrar, salvar e carregar o perfil (ver §9)
  audio/{sfx,loops}/...mp3
  CREDITOS.md                        # gerado pelo script
tools/ (novos)
  tt_freesound.py   # busca CC0 pela chave do Freesound, grava autor/licença/link
  tt_normalizar.py  # ffmpeg: volume uniforme, corta silêncio, confere emenda do loop, MP3
  tt_catalogo.py    # monta os JSONs e o CREDITOS.md
```

Registro de som (exemplo):

```json
{ "id": "porta-madeira-range", "nome": "Porta de madeira rangendo",
  "categoria": "portas", "tags": ["door","creak","porta","masmorra"],
  "emocoes": ["tensao"], "variacoes": ["sfx/porta1.mp3","sfx/porta2.mp3"],
  "fonte": {"tipo":"cc0","autor":"…","url":"…","licenca":"CC0"} }
```

Cenário (modelo do Syrinscape):

```json
{ "id": "taverna-cheia", "nome": "Taverna cheia", "emocoes": ["alegria"],
  "camadas": [{"ambiente":"taverna-murmurio","vol":0.7},{"ambiente":"lareira","vol":0.4}],
  "aleatorios": [{"sfx":["copos","risada","caneca"],"cada":[6,18],"prob":0.8,"pan":"aleatorio"}],
  "musica": {"emocao":"alegria"} }
```

Peso: loop de 20 s a 128 kbps ≈ 320 KB; SFX de 3 s mono a 96 kbps ≈ 36 KB. Meta completa de 250 SFX + 40 loops ≈ **21 MB** (a primeira versão, com 150 SFX e 25 loops, fica em torno de 13 MB), bem abaixo do limite do GitHub Pages (até onde sei, 1 GB por site).

## 6. Funções do site

1. **Cenários:** um toque troca a cena com fade entre camadas; fader por camada; elementos aleatórios ligados e desligados; salvar a versão da mesa.
2. **Pads de SFX:** grade por categoria, busca, variação diferente a cada toque (nunca a mesma duas vezes seguidas), atalho de tecla, **"Mesa de hoje"** (12 a 24 pads fixos, salvos no navegador).
3. **Filtro por emoção:** as mesmas 8 do One-shot (tristeza, saudade, esperança, calma, maravilha, tensão, solenidade, alegria), mais sugeridas 4 novas: **medo, mistério, fúria, épico**. Cada emoção mostra cenários, vinhetas e a música do YouTube, que continua tocando dentro da mesma emoção como na aba atual.
4. **Transmissão online:** reaproveitar o modo `tela.html?online` (Meet e Roll20), com `au.js` e a ponte de áudio que já existem.
5. **Tablet e offline:** service worker, como o que o `sw-cartas.js` já faz.
6. **Créditos:** página gerada automaticamente com autor e link de cada arquivo que exigir.

## 7. Fases

| Fase | Entrega | Depende de |
|---|---|---|
| 0 | Você decide os pontos da §8 | você |
| 1 | `musicrpg/` com catálogo JSON, leitor básico e **perfis** (§9) | sua autorização para criar as tabelas |
| 2 | Scripts de coleta (Freesound CC0, Kenney, OpenGameArt); primeiro lote de ~80 sons | sua chave do Freesound (grátis) |
| 3 | Interface: pads, busca, filtros, "Mesa de hoje" | fase 1 |
| 4 | Cenários em camadas com elementos aleatórios (~15 primeiros) | fases 2 e 3 |
| 5 | Emoções, transmissão online, offline, créditos | fase 4 |

## 8. Decisões fechadas em 30/11/2026

1. **Banco:** projeto Supabase `oneshot-cartas`, tabelas com prefixo `rpg_`. Um projeto novo não foi possível: o plano grátis permite só 2 projetos ativos.
2. **Gênero:** só fantasia medieval na primeira versão.
3. **Perfis:** sem senha, abertos. A tela lista os perfis existentes e qualquer pessoa escolhe um.

## 9. Perfis (sem senha, salvos no banco)

**Fluxo:** tela "Quem está na mesa?" → escolhe um perfil da lista ou cria um novo digitando o nome → entra → escolhe temática, música e cenário. Tudo o que a pessoa mexer fica salvo sozinho e volta igual no próximo acesso, em qualquer aparelho.

**O que fica no perfil (`estado`):** temática e emoção escolhidas, cenário atual e seus volumes por camada, "Mesa de hoje" (os pads fixos), favoritos, músicas tiradas pela engrenagem, cenários personalizados.

**Banco (aplicado em 30/11/2026 no `oneshot-cartas`; o SQL está em `tools/sql/rpg_perfis.sql`):**

- Tabela `rpg_perfis` (nome, exibicao, estado jsonb até 200 KB, criado, atualizado), com RLS ligado e **sem política**: ninguém lê nem escreve direto.
- Três funções: `rpg_perfis_listar()` devolve os nomes para a tela de escolha (sem o estado); `rpg_perfil_entrar(nome, exibicao)` cria o perfil se não existir e devolve o estado; `rpg_perfil_salvar(nome, estado)` grava. É o mesmo padrão que o `cartas.html` já usa (`mesa_aplicar`).
- O site usa a chave pública que já está em `cartas.html`.

**Comportamento no site:** salva 1,5 s depois da última mudança; guarda cópia no aparelho e funciona sem internet, sincronizando quando voltar; em conflito entre aparelhos vale o salvamento mais recente.

**Limite de ser sem senha:** quem digitar o mesmo nome entra no mesmo perfil e pode sobrescrever. Para músicas e cenários isso é pouco grave. Se um dia importar, dá para somar um PIN de 4 dígitos por perfil sem mudar o resto.
