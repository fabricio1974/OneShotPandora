# Music RPG: paridade com sites e apps de áudio para mesa

Pesquisa feita em 30/11/2026 (loop 1). Só entra o que é viável em **site estático, sem áudio gerado por IA, com players do YouTube** (música em `#yt`, ambiente em `#yt2`) e foco **medieval/fantasia**. Ninguém ouviu nada: a tabela compara funcionalidades, não qualidade de som.

## Fontes consultadas
- Tabletop Audio, página "about": https://tabletopaudio.com/about.html (playlists, SoundPads, ferramenta de SoundPad personalizado, links de compartilhamento).
- Post técnico do Tabletop Audio sobre crossfade de cenas do SoundPad: https://www.patreon.com/tabletopaudio/posts/tech-update-168685698
- Syrinscape: https://syrinscape.com/best-ttrpg-sound-app/ (cena com um clique, biblioteca de ambientes prontos, Nova).
- Kenku FM (GitHub): https://www.github.com/owlbear-rodeo/kenku-fm (áudio local e de sites para o Discord, Stream Deck, controle remoto por HTTP, saídas múltiplas).
- Foundry VTT, módulo Crossblade: https://foundryvtt.com/packages/crossblade (camadas sincronizadas com crossfade por evento).
- Moodist: https://github.com/remvze/moodist (mistura de camadas, temporizador de sono com fade, presets, links de mix compartilháveis, PWA offline).
- Ambient Mixer, Roll20 e Foundry (playlists nativas): só aparecem pelos resultados de busca; **não abri essas páginas**, então o que digo deles na tabela é conhecimento geral e está marcado com (?).

Limite honesto: as páginas do Syrinscape e do Kenku FM que consegui abrir não detalhavam todos os recursos (por exemplo, "intensidade" e "elementos" do Syrinscape não apareceram), então os marquei com (?).

## Tabela

Legenda de esforço: P = pequeno (horas), M = médio (um dia), G = grande (vários dias ou depende de infra). Prioridade: A = fazer logo, B = depois, C = só se sobrar tempo, X = inviável aqui.

| Funcionalidade | Quem tem | Nós temos? | Esforço | Prioridade |
|---|---|---|---|---|
| Biblioteca por clima/cena/emoção, busca | Tabletop Audio, Syrinscape, Ambient Mixer | Sim (visões Tipo de cena, Emoção, Temática; busca; filtros combate/tranquila) | , | , |
| Playlists/pastas do usuário, favoritas | Tabletop Audio (salvas só no aparelho), Foundry, Roll20, Kenku FM | Sim, e salvas no perfil (Supabase) | , | , |
| Adicionar música própria por link | Kenku FM (navegador embutido, YouTube), Foundry/Roll20 (arquivo/URL) | Sim (link do YouTube) | , | , |
| Ambiente tocando junto com a música | Tabletop Audio (música + SoundPad), Syrinscape | Sim (dois players) | , | , |
| Volume separado música/ambiente | quase todos | Sim | , | , |
| **Cenas salvas** (música + ambiente + volumes com um clique) | Syrinscape ("cena com um clique"), Tabletop Audio (SoundPad salvo), Foundry (cenas ligadas a playlists) | **Sim, nesta rodada** (aba Cenas) | M | feito |
| **Tela de uso rápido na mesa** (botões grandes, controle de tudo) | Syrinscape, Stream Deck com Kenku FM | **Sim, nesta rodada** (aba Cenas) | M | feito |
| **Fade ao trocar** música ou ambiente | Tabletop Audio (crossfade de cena), Foundry (módulos), Moodist (fade ao ligar/parar) | **Sim, nesta rodada** (descida e subida, 0/2/4/8 s) | P | feito |
| Crossfade verdadeiro (dois sons ao mesmo tempo) | Tabletop Audio, Foundry Crossblade | Não: cada tipo tem 1 player. Daria com 2 players por tipo, mas o YouTube costuma travar iframes extras no celular (?) | G | C |
| **Temporizador de sono** com fade | Moodist | **Sim, nesta rodada** (15 a 90 min, fade de 20 s) | P | feito |
| **Atalhos de teclado** | Kenku FM/Stream Deck (hardware), Roll20/Foundry (parcial) (?) | **Sim, nesta rodada** | P | feito |
| **Histórico de tocadas** | Foundry/Roll20 (?) | **Sim, nesta rodada** (12 últimas) | P | feito |
| Mixer de várias camadas de ambiente ao mesmo tempo | Ambient Mixer, Moodist, Tabletop Audio SoundPad (até 40 sons), Syrinscape | Não. Com 1 player de ambiente é inviável. Só viraria possível com arquivos próprios (CC0) tocados por Web Audio | G | B (depende de hospedar áudio) |
| Sons pontuais ("one-shots": espada, porta, trovão) | Tabletop Audio SoundPads, Syrinscape, Kenku FM soundboard | Não. Precisa de arquivos locais; a lista CC0 em "Cenários e efeitos" é o começo | G | B |
| Sons aleatórios que aparecem aos poucos (corvo, passos, gota) | Syrinscape, Ambient Mixer, Tabletop Audio | Não (mesma dependência de arquivos locais) | G | B |
| Link de compartilhamento (cena) | Tabletop Audio, Moodist | **Sim, loop 2** (botão de link na cena; abre num cartão "Cena recebida") | M | feito |
| Exportar/importar cenas e pastas (arquivo JSON) | Moodist (presets), Kenku FM (backup) (?) | **Sim, loop 2** (mescla, nunca apaga) | P | feito |
| Controle remoto pelo celular do mestre / segunda tela | Kenku FM (HTTP), Syrinscape (app) | Não. Dá para o mesmo perfil abrir em dois aparelhos, mas sem comando entre eles | G | C |
| Controles do sistema via Media Session | apps nativos | **Sim, loop 2** (título, capa, play/pause/anterior/próxima/±10 s/parar). Não testado em aparelho real | P | feito |
| Instalável/offline (PWA) | Moodist | Não, e o áudio é do YouTube, então offline não serve | M | X |
| Transmitir para o Discord | Kenku FM | Não. Exige app de desktop | G | X |
| Integração com VTT (Foundry/Roll20) | Foundry, Roll20 | Não aplicável | , | X |
| Zonas/música generativa original | Tabletop Audio Zones | Não. Proibido (sem áudio gerado) | , | X |
| Reordenar cenas e faixas de pasta; renomear cena | Foundry, Roll20 (?) | **Sim, loop 2** (botões, sem arrastar) | M | feito (arrastar: C) |
| Estimativa de duração/loop de faixa ("repetir faixa", A-B) | Tabletop Audio (loop) | Parcial (repetir faixa sim, trecho A-B não) | P | C |
| Acessibilidade (teclado, leitor de tela) | variável | Melhorou nesta rodada (ver abaixo) | P | contínuo |

## O que entrou no loop 1
1. **Troca suave** (música e ambiente): descida e subida do volume, escolha 0/2/4/8 s, guardada no perfil. Não é crossfade de verdade.
2. **Cenas salvas** + **tela de uso rápido** (aba "Cenas"): salva o que está tocando (música com a lista de origem, ambiente, os dois volumes); um toque reaplica; teclas 1 a 9.
3. **Temporizador de sono**: 15/30/45/60/90 min; ao fim, os dois sons baixam em 20 s e param. Pílula com a contagem na barra inferior, toque cancela.
4. **Atalhos de teclado**: Espaço, N, P, J, L, + e −, M, A, 1 a 9, ?.
5. **Histórico**: últimas 12 músicas tocadas, na aba Cenas.

Por que estas e não outras: são as que dão sensação de "app de mesa" (cena em um clique, fade) com risco baixo: não mexem em catálogo, não exigem áudio hospedado, e o estado novo (`cenas`, `recentes`, `trans`) é só um acréscimo ao JSON do perfil, com valores padrão para perfis antigos.

## O que entrou no loop 2
1. **Backup JSON** (aba Cenas): baixa cenas, pastas, favoritas e músicas por link; importar **soma** ao perfil (duplicatas puladas, limites 40 cenas/60 pastas, IDs validados contra o catálogo, textos higienizados, arquivo até 600 KB).
2. **Link de cena**: `#cena-1-<música>-<ambiente>-<vol>-<volamb>-<nome em hex>`, só letras, números e hífens (cada ID do YouTube, que tem `_` e `-`, vai em base 62). Só IDs do catálogo do site viajam; música adicionada por link não vai. Quem abre escolhe o perfil e vê o cartão "Cena recebida" (Tocar agora / Salvar / Dispensar); tocar exige o clique por causa do autoplay.
3. **Renomear e reordenar** cenas (setas, lápis, Esc cancela) e **subir/descer faixas** em pastas e Favoritas (respeita o filtro Combate/Tranquilas).
4. **8 cenas prontas medievais** (Taverna, Viagem na estrada, Combate, Masmorra, Cidade, Floresta, Cripta, Batalha final), abertas por padrão em perfil sem cenas; só IDs já existentes, sem voz, sem aviso de dúvida. Escolhidas pelo nome e clima, **sem ouvir**.
5. **Media Session**.
6. **Foco (t41)**: causa achada. O `<details>` dispara `toggle` depois do clique; um redesenho nesse intervalo fechava o grupo e o foco ia para o body. Agora o estado aberto é lido do DOM antes de redesenhar (`guardaAbertas`), e há teste determinístico (clique e foco no mesmo tick).
Outros bugs: histórico guardava o contexto "busca" (fila quebrada ao reabrir); painel antigo vazava para o perfil seguinte ao trocar; `ev.key` indefinido (autofill) quebrava o atalho; cena salva sem limite de 40.

## Próximos loops (ordem sugerida)
1. Testar em celular real: Media Session com iframes do YouTube, link de cena no WhatsApp, importação de arquivo no iOS.
2. Áudio hospedado próprio (CC0) para mixer, one-shots e sons aleatórios (ver abaixo, depende de decisão).
3. Arrastar e soltar; renomear música adicionada por link; reordenar pastas.
4. Cenas com mais de um ambiente só se houver áudio próprio.
5. Crossfade real só se a medição mostrar que o YouTube aguenta dois players por tipo.

## Itens antigos (loop 1), ainda válidos
1. Exportar/importar cenas e pastas em JSON (backup do perfil, P).
2. Link de compartilhamento de cena (parâmetro na URL, que aplica a cena sem precisar de perfil, M).
3. Decidir sobre áudio hospedado próprio (CC0): destrava mixer de camadas, one-shots e sons aleatórios, que são o maior buraco restante frente a Tabletop Audio/Syrinscape/Ambient Mixer. Precisa de decisão de armazenamento e licença.
4. Reordenar cenas e faixas; renomear cena.
5. Cenas por tag ("combate", "taverna", "viagem") já pré-prontas com o catálogo medieval, como ponto de partida para quem tem perfil vazio.
6. Teste de crossfade real com dois players por tipo, só se a medição mostrar que o YouTube aguenta no celular.
