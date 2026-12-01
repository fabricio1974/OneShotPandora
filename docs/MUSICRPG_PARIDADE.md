# Music RPG: paridade com sites e apps de áudio para mesa

Pesquisa feita em 30/11/2026 (loop 1; loop 3 atualizou o mixer). Só entra o que é viável em **site estático, sem áudio gerado por IA, com players do YouTube** (música em `#yt`, ambientes em `#yt2` a `#yt5`, uma camada por player) e foco **medieval/fantasia**. Ninguém ouviu nada: a tabela compara funcionalidades, não qualidade de som.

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
| Ambiente tocando junto com a música | Tabletop Audio (música + SoundPad), Syrinscape | Sim (música + até 4 camadas de ambiente) | , | , |
| Volume separado música/ambiente | quase todos | Sim | , | , |
| **Cenas salvas** (música + ambiente + volumes com um clique) | Syrinscape ("cena com um clique"), Tabletop Audio (SoundPad salvo), Foundry (cenas ligadas a playlists) | **Sim, nesta rodada** (aba Cenas) | M | feito |
| **Tela de uso rápido na mesa** (botões grandes, controle de tudo) | Syrinscape, Stream Deck com Kenku FM | **Sim, nesta rodada** (aba Cenas) | M | feito |
| **Fade ao trocar** música ou ambiente | Tabletop Audio (crossfade de cena), Foundry (módulos), Moodist (fade ao ligar/parar) | **Sim, nesta rodada** (descida e subida, 0/2/4/8 s) | P | feito |
| Crossfade verdadeiro (dois sons ao mesmo tempo) | Tabletop Audio, Foundry Crossblade | Não: cada tipo tem 1 player. Daria com 2 players por tipo, mas o YouTube costuma travar iframes extras no celular (?) | G | C |
| **Temporizador de sono** com fade | Moodist | **Sim, nesta rodada** (15 a 90 min, fade de 20 s) | P | feito |
| **Atalhos de teclado** | Kenku FM/Stream Deck (hardware), Roll20/Foundry (parcial) (?) | **Sim, nesta rodada** | P | feito |
| **Histórico de tocadas** | Foundry/Roll20 (?) | **Sim, nesta rodada** (12 últimas) | P | feito |
| Mixer de várias camadas de ambiente ao mesmo tempo | Ambient Mixer, Moodist, Tabletop Audio SoundPad (até 40 sons), Syrinscape | **Sim, loop 3, parcial**: até 4 camadas (um player do YouTube cada), volume, mudo, trocar e remover por camada. Não são 40 sons, e não há one-shots nem sons aleatórios (isso segue dependendo de arquivos próprios) | G | feito (limite de 4) |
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
| Reordenar cenas e faixas de pasta; renomear cena | Foundry, Roll20 (?) | **Sim, loop 2** (botões), **loop 3** (arrastar cenas com o mouse) e **loop 5** (arrastar pela alça no toque; faixas de pasta seguem só com botões) | M | feito |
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

## O que entrou no loop 3
1. **Mixer de ambientes** (aba "Cenários e efeitos", topo): até **4 camadas** ao mesmo tempo. Cada camada é um player próprio (`#yt2` a `#yt5`), criado só quando é usado pela primeira vez e depois reaproveitado (o iframe já liberado pelo navegador não é refeito). Por camada: volume, mudo, **Trocar** (marca a camada e o próximo ambiente clicado entra no lugar, com troca suave), remover (com descida suave) e repetição do vídeo ao acabar. Volume final da camada = volume geral × volume da camada. Se um vídeo não abre, a camada tenta o próximo vídeo do mesmo ambiente (`videos`); se nenhum abre, ela sai do mixer com aviso e as outras seguem.
2. **Modo de clique**: "Somar camada" (padrão: cada ambiente clicado vira uma camada; clicar de novo nele o tira) ou "Só um (trocar)" (o clique troca tudo por esse ambiente, como era antes). Guardado no perfil (`ambModo`).
3. **Resumo na barra inferior**: o botão da folha mostra o número de camadas e o título lista os nomes; tocar nele para todas.
4. **Parar tudo, Pausar/Continuar tudo, Baixar tudo aos poucos, temporizador de sono, tecla A e Media Session** valem para todas as camadas. Correção junto: o temporizador antes deixava de fora o que ainda estava carregando; agora encerra tudo.
5. **Cenas guardam camadas**: campo novo `ambs: [{k, v (0 a 100), m (mudo 0/1)}]`; o campo antigo `amb` continua sendo a primeira camada, então cenas antigas (só `amb`) e perfis antigos funcionam sem migração. Aplicar uma cena mantém as camadas que já tocam, troca as que sobram pelas novas (reaproveitando o player) e soma ou tira o resto.
6. **Link de cena**: um ambiente com volume padrão continua em `#cena-1-...` (iguais aos links antigos). Com mais de uma camada, volume diferente ou mudo, usa `#cena-2-<música|x>-<vol>-<volamb>-<nome em hex|x>` seguido de até 4 pares `-<ambiente em base 62>-<[m]volume da camada>` (`m` = mudo). Só letras, números e hífens. Link inválido, com ID fora do catálogo, repetido ou com mais de 4 camadas é recusado.
7. **Backup JSON**: as cenas exportam `ambs` (versão do arquivo segue 1: o campo é só um acréscimo). Ao importar, `ambs` é higienizado (até 4, IDs que existem em `ambientes.json`, sem repetição, volume 0 a 100); arquivo antigo, só com `amb`, continua valendo.
8. **8 cenas prontas ganham 1 camada extra** (IDs já existentes em `ambientes.json`, escolhidos pelo nome e sem ouvir): Taverna + chuva; Viagem na estrada + vento; Combate + vento; Masmorra + fogueira (tochas); Cidade + porto; Floresta + chuva leve; Cripta + caverna gotejando; Batalha final + campo de batalha. Quem já adicionou as prontas antes continua com a versão de 1 ambiente (não é reescrita).
9. **Busca e favoritos em Cenários e efeitos**: busca por texto (grupo ou nome, sem acento, todas as palavras), também na lista CC0; estrela em cada ambiente, grupo "Favoritos" no topo e botão "Só favoritos" (`ambFav`, até 100, guardado no perfil). Durante a busca os grupos que casam ficam abertos sem gravar isso como preferência.
10. **Arrastar e soltar cenas** (HTML5, mouse): soltar sobre outra cena toma a posição dela. As setas seguem, e são o único jeito no toque.

Bugs achados na revisão e corrigidos: (a) a marcação "tocando" dos ambientes sumia ao mudar a música com a aba de ambientes aberta (`marcaAtual` mexia nas linhas de ambiente); (b) o temporizador de sono não encerrava um ambiente ainda carregando; (c) se `ambientes.json` falhasse, a aba ficava em "Carregando…" para sempre; (d) `vol`/`ambVol` vindos do banco não eram validados (valor sujo quebrava o volume); (e) o redesenho automático durante o arraste de uma cena cancelaria o arraste.

Limites assumidos: 4 camadas + 1 música = **5 iframes do YouTube**; cada camada baixa e decodifica um vídeo, então em celular fraco o ideal é 2 ou 3. O navegador pode bloquear som que começa sem toque: o primeiro ambiente nasce de um clique, mas players criados depois ainda dependem de o navegador manter a permissão da página. Não é crossfade verdadeiro, e o loop é só "voltar ao início quando o vídeo acaba" (pode haver um pequeno silêncio na emenda).

## O que entrou no loop 4 (fluidez e experiência de uso)
Auditoria feita com capturas de tela em 390 px e 1100 px (primeiro acesso, "taverna agora", "começou o combate", barra, gaveta, mixer, abas).

**Fricções achadas e o que foi feito**
1. Combate rápido não existia (era: aba Músicas, categoria, grupo, filtro). Agora a barra inferior tem **Combate**, **Calma** e **Pausar/Continuar tudo**, sempre à mão (teclas C, T). Sorteiam entre as músicas do tipo (campo `md` do catálogo), respeitam "Só instrumental" e as tiradas, evitam as 12 últimas e a atual; tocar de novo troca de música; ao acabar, vem outra do mesmo tipo. Ficam marcados enquanto valem. Não respeitam os filtros de emoção/combate da tela (de propósito).
2. "Taverna agora": nas Cenas prontas há **Tocar** (adiciona a cena e toca): aba Cenas + 1 toque. A busca agora também acha pelo nome do grupo ("taverna").
3. Celular: cabeçalho e abas ocupavam ~270 px; agora ~150 (abas numa linha, nomes curtos: Músicas, Pastas, Ambientes, Cenas; chips de emoção numa linha rolável). Abas **fixas no topo** (alcançáveis com a lista longa). Cada aba lembra a rolagem.
4. Alvos de toque: tudo ≥ 44 px no celular (botões, abas, resumos, campos, links, barra inferior); botões de estrela/opções não esticam mais.
5. Carregamento e erro: tela de perfis aparece já com esqueleto; catálogo e ambientes com erro mostram mensagem e **Tentar de novo**; perfis/entrar com tempo limite (antes podia ficar "carregando" para sempre); "entrando…"; YouTube bloqueado/lento avisa e não fica preso; "carregando…" na barra até a música começar; vídeo que não abre avisa.
6. Estados vazios com orientação: card de primeiros passos (some com "Entendi", guardado no perfil como `dicaOk`), busca sem resultado (Limpar a busca / filtros), filtros que zeram a lista, resultados limitados a 50 com "Mostrar os outros", mixer vazio.
7. Redesenho sem piscar: faixas fechadas não são mais montadas (`data-lazy`); abrir o menu da faixa troca só a linha; a gaveta mantém rolagem, foco e capa; rótulo "Tocar outra desta lista" sem refazer a tela; ao abrir um grupo lá embaixo a página rola até o título.
8. Texto/tema: placeholder legível, avisos em fade curto, `prefers-reduced-motion` desliga animações e transições; `touch-action: manipulation` (sem atraso de 300 ms); contraste do texto medido ≥ 4,5:1.

**Medidas (Playwright, pior caso: 298 faixas montadas, tudo aberto)**: clique→redesenho (2 quadros) antes: 75-96 ms (1100 px) e 380-550 ms (390 px, CPU 4x mais lenta). Agora: 23-40 ms e 29-215 ms. Com poucos grupos abertos (caso comum): 17-34 ms; 4x: ~100 ms incluindo 2 quadros. Ganhos: corpos fechados não montados e `content-visibility:auto` nas linhas.

**Testes**: `t45` (novo) cobre tudo acima; t33, t36, t40, t41, t43, t44 seguem passando.

**Não verificado**: aparelho real (toque, teclado virtual, YouTube de verdade, som); desempenho em celular real; leitor de tela; contraste só do texto (não de bordas/ícones, nem de fundos translúcidos); a escolha de Combate/Calma depende da etiqueta `md` do catálogo, sem ouvir; emulação de CPU 4x é aproximada.

**Restantes para o loop 5 (priorizado)**: (1) abrir direto em Cenas para quem já tem cenas (hoje abre em Músicas); (2) atalho "Taverna/Viagem/Masmorra" na barra ou favoritos de cenas; (3) arrastar cenas no toque; (4) teste em celular real; (5) gaveta com botão fechar e gesto de descer; (6) mixer: salvar preset só de ambiente.

## O que entrou no loop 5 (final: fluidez, revisão visual e auditoria)
1. **Abre em Cenas** quando o perfil já tem cenas (perfil novo continua em Músicas). Link de cena recebido também abre em Cenas, como antes. Nenhum teste antigo dependia disso (todos criam perfil novo).
2. **Cenas fixadas na barra** (alfinete em cada cena, até 8): chips de 44 px na barra inferior, um toque aplica a cena de qualquer aba; o chip fica marcado enquanto a cena "vale" (mesma música e mesmas camadas). Campo novo `fv: 1` na cena (acréscimo; entra no backup).
3. **Gaveta**: alça no topo e botão X (devolve o foco ao botão do player), mais Esc. **Gesto de descer** com pointer events (mouse, toque, caneta): arrastar a alça fecha se passar de ~70 px ou for um empurrão rápido; arrasto curto e lento volta; toque na alça também fecha. Testado com toque real via CDP.
4. **Arrastar cenas no toque**: alça (⋮⋮) em cada cena, pointer events, rolagem automática perto das bordas. Mouse segue com o arrastar nativo; as setas continuam.
5. **Presets só do mixer** (`mixers`, até 12): salva só as camadas de ambiente (volume e mudo), sem música; um toque recria as camadas em qualquer momento. Entram no backup JSON (importação soma, higieniza, sem duplicar).
6. **Revisão por capturas** (390 e 1100 px; `prefers-color-scheme` escuro e claro) de perfis, Músicas (com grupo aberto), Pastas, Ambientes (vazio, mixer, presets), Cenas (vazio com prontas, cheio), gaveta e barra. Corrigido: nomes de faixa espremidos em listas aninhadas no celular (menos preenchimento); ferramentas de cena com botão de lixeira caindo sozinho numa linha (desktop) e linhas esticadas; controles da camada do mixer quebrando em duas linhas no celular (agora uma linha, "Trocar" vira só ícone); cenas prontas no celular conferidas (botões Tocar/Adicionar em largura total, legíveis).
7. **Auditoria de segurança e robustez**: o estado do perfil vem de um banco **sem senha** (quem souber o nome do perfil pode gravar qualquer coisa) e do localStorage, então agora é **saneado ao entrar** (`limpaEstado`): ids de pasta/cena/preset só `[\w-]`, chaves de vídeo só 11 caracteres válidos, textos sem controle e com limite, números limitados, listas com teto, `fv` até 8. Antes, `id` de cena, de pasta e `k` de música personalizada iam sem escape para atributos HTML (XSS possível por perfil adulterado); agora são validados **e** escapados. Também: resposta estranha do banco (`null`, objeto) ao listar ou entrar vira modo offline em vez de travar em "entrando…"; localStorage corrompido (`{quebrado`, `null`, lista, texto) não derruba; links do CC0 só `https`; nome vindo do oEmbed é higienizado. O hash de link já era validado por regex estrita (conferido de novo com entradas hostis e um hash de 5000 caracteres).
8. **Acessibilidade básica**: contorno de foco também em `select`, links e `tabindex`; gaveta como região rotulada; todos os botões, campos, links e resumos visíveis têm nome acessível (verificado por script nas quatro abas); alfinete e chips com `aria-pressed`.

Testes: `t46` (novo, cobre tudo acima); t33, t36, t40, t41, t43, t44, t45 seguem passando.

**Tema claro**: o site só tem tema escuro (a variável `tema` do perfil nunca foi usada). Capturei também com `prefers-color-scheme: light` e o resultado é idêntico ao escuro (por isso não há tela clara quebrada), mas **não existe** versão clara.

## Estado final: o que o site tem hoje frente a Tabletop Audio, Syrinscape e Kenku FM
Resumo (detalhe na tabela do começo). Todos os pontos de "tem" valem para áudio **do YouTube**; nada foi ouvido.

| Área | Music RPG | Tabletop Audio | Syrinscape | Kenku FM |
|---|---|---|---|---|
| Biblioteca medieval por clima, busca, favoritas, pastas, música por link | Sim | Sim (próprio) | Sim (próprio, pago) | Só o que você traz |
| Música + ambiente com volumes separados | Sim | Sim | Sim | Sim |
| Mixer de camadas | Até 4 (vídeos do YouTube), presets | SoundPad, até ~40 sons | Sim, com elementos | Soundboard |
| Cena de 1 toque, atalhos, barra de cenas fixadas, teclas 1-9 | Sim | SoundPad salvo | Sim | Sim (Stream Deck) |
| Fade, temporizador de sono, histórico, link de cena, backup | Sim (fade = descer e subir) | Crossfade real | Sim | Parcial |
| Uso no celular (toque, gaveta, gesto) | Sim, sem PWA | Site | App nativo | Não (desktop) |
| One-shots (espada, porta, trovão) | **Não** | Sim | Sim | Sim |
| Sons aleatórios que surgem aos poucos | **Não** | Sim | Sim | Não |
| Crossfade real (dois sons ao mesmo tempo) | **Não** | Sim | Sim | Sim |
| Áudio próprio / offline | **Não** | Sim | Sim | Sim (local) |
| Discord, controle remoto, VTT | **Não** | Não | Parcial | Sim |

**O que falta e por quê**
- **Áudio próprio CC0**: exige hospedar arquivos (armazenamento, licença e conferir cada um de ouvido); sem isso não há one-shots nem sons aleatórios. A lista CC0 de "Cenários e efeitos" é só o ponto de partida e **não toca**. Sem áudio gerado por IA, por regra.
- **One-shots e sons aleatórios**: dependem de arquivos curtos locais; com vídeos do YouTube o atraso e o tamanho do vídeo inviabilizam.
- **Crossfade real**: pediria dois players por tipo; no celular o YouTube costuma travar iframes extras (?). Hoje são 5 iframes no máximo.
- **Discord, controle remoto, PWA offline**: exigem app de desktop ou áudio local; o YouTube não funciona offline.
- **Tema claro**, **arrastar faixas dentro de pastas** (só botões), **renomear música por link**, **reordenar pastas**: não feitos por prioridade.

## Próximos passos sugeridos
1. Testar em celular real (toque, teclado virtual, YouTube de verdade, Media Session, importação no iOS, link no WhatsApp, 3 a 4 camadas).
2. Decidir o áudio próprio CC0 (destrava one-shots, aleatórios e crossfade real).
3. Tema claro; arrastar faixas em pastas; reordenar pastas.
4. Pôr uma senha ou token simples nos perfis (hoje qualquer pessoa com o nome edita o perfil; o saneamento reduz o dano, não resolve a autenticação).
