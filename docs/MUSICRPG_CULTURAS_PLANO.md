# Music RPG: plano de culturas e regiões (visão 'tema')

Data do plano: 2026-12-01. Estado: planejamento (nenhum link selecionado). Dados completos em `tools/curadoria/culturas_plano.json`.

## 1. Objetivo e regras

Ampliar a visão 'tema' com culturas/regiões do mundo, usando músicas estereotipadas (o que qualquer pessoa associa ao lugar), instrumentais, tradicionais, de YouTube, sem áudio gerado por IA.

- Somente links do YouTube; nenhuma faixa gerada por IA (descartar canais de 'ambient/relaxing' sem autoria)
- Preferir instrumental; voz só se for vocalise/coro sem palavras e marcada voc=1
- Preferir intérpretes nomeados e gravações de selo/arquivo; evitar 'Xxx music for sleeping/study'
- Instrumentos tradicionais > pop moderno: sintetizadores só quando o artista é referência (Kitarō, Vangelis)
- Fantasia: preferir o que soa atemporal; marcar anacrônicos (blues, jazz, reggae, tango) como 'cidade/porto/moderno'
- Não repetir faixas já no catálogo (checar 'k' do YouTube em faixas[]; uma faixa pode estar em mais de um grupo via 'tm')
- Cada faixa recebe tm=[id do grupo sem 't-'] além dos campos de cena/emoção já usados (cena, em, md, voc)
- Música ritual/religiosa viva (candomblé, vodou, sufi, Tibete, Jongmyo): só instrumental, uso respeitoso; sem cantos sagrados

## 2. Resumo

- 53 grupos no plano: 44 novos e 9 reforços de grupos existentes (mesmo id, mais faixas).
- 356 obras/artistas emblemáticos listados (nomes reais; confiança 'a' alta, 'm' média, 'b' baixa/validar). Meta de curadoria: cerca de 6-10 faixas por grupo novo, ou seja, 330 a 420 faixas novas.
- Já cobertos e NÃO duplicados: França, Itália, Espanha (5), Irlanda/Escócia, Alemanha/Áustria, Rússia/Leste, Grécia (5), Oriente Médio árabe (5), Índia (5, só sitar), China (5), Japão (46), Brasil choro (6), México+tango (5), Nórdico, Ásia Central/Mongólia (15), Cigano/Balcãs (5), Faroeste, Piratas, Medieval, Tambores.
- Busca web (conferência): confirmei existência de Quinteto Armorial, Hwang Byungki (Chimhyangmu), Ballaké Sissoko e Vincent Segal (Chamber Music), Xochipilli (Chávez) e Apocalypto (Horner). Os demais títulos vêm de conhecimento próprio; todos precisam de checagem do vídeo no YouTube na hora da seleção (marcados com confiança).

## 3. Estrutura proposta (categorias e grupos)

Os grupos existentes ficam em `tc-fr`. Grupos novos entram em categorias regionais novas. Convenção: `tm` da faixa = id sem o prefixo `t-`.

| Categoria | id | hue | Subtítulo |
|---|---|---|---|
| Brasil | tc-br | 130 | Samba, Nordeste, sertão e raízes afro |
| América do Norte | tc-na | 220 | Apalaches, Nova Orleans, Canadá e povos nativos |
| América Latina e Caribe | tc-la | 15 | Tango, Andes, Mesoamérica e ilhas |
| África | tc-af | 30 | Kora, mbira, Etiópia, Magrebe e Nilo |
| Ásia e Sudeste Asiático | tc-as | 345 | Coreia, Japão tradicional, gamelão e Himalaia |
| Oriente Médio e Cáucaso | tc-me | 50 | Anatólia, Pérsia, duduk e klezmer |
| Oceania e Pacífico | tc-oc | 185 | Didgeridoo, ukulele e tambores polinésios |
| Europa (lacunas) | tc-eu | 140 | Portugal, Gales, Bretanha, Báltico e Polônia |

### Brasil (tc-br)

| id | Grupo | Subtítulo | hue | Tipo | Rodada | Prior. | Faixas | Já coberto |
|---|---|---|---|---|---|---|---|---|
| t-bsb | Samba e bossa nova | Violão de João, piano de Jobim e samba-jazz | 125 | novo | 1 | alta | 6-10 | não |
| t-bne | Nordeste: baião, forró e frevo | Sanfona, rabeca, armorial e orquestra de frevo | 100 | novo | 1 | alta | 6-10 | não (choro está em t-br) |
| t-bcp | Capoeira, berimbau e Afro-Brasil | Berimbau, atabaque e tambores de terreiro | 145 | novo | 1 | alta | 6-10 | não |
| t-bvc | Viola caipira e sertão | Viola de dez cordas, moda de viola e sertão | 85 | novo | 2 | média | 6-10 | não |

### América do Norte (tc-na)

| id | Grupo | Subtítulo | hue | Tipo | Rodada | Prior. | Faixas | Já coberto |
|---|---|---|---|---|---|---|---|---|
| t-usa | Apalaches, bluegrass e country | Banjo, fiddle, violão e serra enevoada | 205 | novo | 1 | alta | 6-10 | não |
| t-usn | Nova Orleans, ragtime e jazz tradicional | Dixieland, second line, ragtime e piano de bordel | 215 | novo | 1 | alta | 6-10 | não |
| t-usb | Blues, delta e gospel instrumental | Slide, harmônica, órgão e espiritual sem palavras | 235 | novo | 1 | alta | 6-10 | não |
| t-cd | Canadá | Rabeca de Cape Breton, Québec, voyageurs e Métis | 225 | novo | 1 | alta | 6-10 | parcial (celta em t-ir) |
| t-na | Povos nativos da América do Norte | Flauta nativa, tambor e paisagem aberta | 210 | novo | 1 | alta | 6-10 | parcial (trilhas de cinema sobre o tema em t-cin) |

### América Latina e Caribe (tc-la)

| id | Grupo | Subtítulo | hue | Tipo | Rodada | Prior. | Faixas | Já coberto |
|---|---|---|---|---|---|---|---|---|
| t-ag | Argentina e Rio da Prata | Tango, milonga, zamba e harpa paraguaia | 5 | novo | 1 | alta | 6-10 | parcial (tango em t-mx: 3 faixas) |
| t-mj | México regional: son jarocho e huapango | Arpa jarocha, jarana, huapango e acordeão norteño | 10 | novo | 1 | alta | 6-10 | não |
| t-az | Pré-hispânico: Azteca e Maia | Flautas de barro, huehuetl, ocarinas e caracóis | 355 | novo | 1 | média | 5-8 | não |
| t-an | Andes | Quena, zampoña, charango e ronroco | 20 | novo | 2 | média | 6-10 | não (só El Cóndor Pasa implícito em 0 faixas) |
| t-co | Colômbia e Venezuela | Cumbia, vallenato, gaitas e harpa llanera | 0 | novo | 2 | média | 6-10 | não |
| t-cu | Cuba | Mambo, danzón, descarga e violão de Brouwer | 355 | novo | 2 | média | 6-10 | não |
| t-ja | Jamaica e Caribe anglófono | Reggae instrumental, ska, steelpan e calypso | 125 | novo | 2 | média | 6-10 | não |
| t-ht | Haiti e Caribe francófono/afro | Tambores de rara, vodou e ritmos da diáspora | 350 | novo | 3 | baixa | 3-5 | não |

### África (tc-af)

| id | Grupo | Subtítulo | hue | Tipo | Rodada | Prior. | Faixas | Já coberto |
|---|---|---|---|---|---|---|---|---|
| t-ao | África Ocidental: kora e griots | Kora, balafon, ngoni e djembé do Mali, Senegal e Guiné | 40 | novo | 1 | alta | 6-10 | não |
| t-ae | Etiópia e Chifre da África | Ethio-jazz, krar, masenqo e begena | 55 | novo | 1 | alta | 6-10 | não |
| t-as | África Austral: jazz e mbira | Mbira, marimba, piano de Abdullah Ibrahim e metais de Masekela | 25 | novo | 1 | alta | 6-10 | não |
| t-al | África Oriental e Madagascar | Valiha, ilimba, adungu e tambores de Burundi | 15 | novo | 2 | média | 6-10 | não |
| t-mg | Magrebe e deserto | Gnawa, rhaita de Jajouka, oud tunisiano e guitarra tuaregue | 35 | novo | 1 | alta | 6-10 | parcial (oud árabe em t-ar) |
| t-eg | Egito e Núbia | Piano de Khairat, oud núbio, percussão e Aida | 48 | novo | 2 | média | 6-10 | parcial (oud em t-ar) |
| t-afc | África Central e floresta equatorial | Polifonia pigmeia, sanza e rumba instrumental | 70 | novo | 3 | baixa | 4-6 | não |
| t-cv | Cabo Verde e lusofonia africana | Morna instrumental, cavaquinho e violão | 25 | novo | 3 | baixa | 3-5 | não |

### Ásia e Sudeste Asiático (tc-as)

| id | Grupo | Subtítulo | hue | Tipo | Rodada | Prior. | Faixas | Já coberto |
|---|---|---|---|---|---|---|---|---|
| t-jt | Japão tradicional | Shamisen, biwa, koto, gagaku e flauta shinobue | 348 | novo | 1 | alta | 6-10 | parcial (koto e shakuhachi presentes em t-jp) |
| t-kr | Coreia | Gayageum, geomungo, samulnori e música de corte | 335 | novo | 1 | alta | 6-10 | não |
| t-id | Indonésia: gamelão javanês e balinês | Metalofones, gongos e suling | 320 | novo | 2 | média | 6-10 | não |
| t-th | Tailândia, Camboja, Laos e Mianmar | Piphat, ranat, khene e saung | 330 | novo | 2 | média | 6-10 | não |
| t-vn | Vietnã | Dan bau, dan tranh, dan nguyet e sao truc | 325 | novo | 2 | média | 6-10 | não |
| t-ph | Filipinas e arquipélago Malaio | Kulintang, kubing e rondalla | 315 | novo | 3 | baixa | 5-7 | não |
| t-ti | Tibete, Nepal e Himalaia | Tigelas, trompas dungchen, flautas e sarangi | 340 | novo | 2 | média | 6-10 | parcial (cantos fora; ca cobre estepe) |
| t-ok | Okinawa e Ryukyu | Sanshin e reino de Ryukyu | 355 | novo | 3 | baixa | 3-5 | não |

### Oriente Médio e Cáucaso (tc-me)

| id | Grupo | Subtítulo | hue | Tipo | Rodada | Prior. | Faixas | Já coberto |
|---|---|---|---|---|---|---|---|---|
| t-tr | Turquia e Anatólia | Saz, ney, kanun e marchas mehter otomanas | 45 | novo | 2 | média | 6-10 | parcial (oud/ney em t-ar) |
| t-pe | Pérsia e Irã | Santur, tar, kamancheh e setar | 60 | novo | 2 | média | 6-10 | parcial (oud árabe em t-ar) |
| t-cs | Cáucaso e Armênia | Duduk, zurna, kamancheh e polifonia georgiana | 65 | novo | 2 | média | 6-10 | não (duduk aparece em trilhas de t-cin) |
| t-kl | Klezmer e música judaica | Clarinete, violino e cimbalom de casamento | 75 | novo | 2 | média | 6-10 | parcial (violino cigano em t-cig; leste em t-ru) |

### Oceania e Pacífico (tc-oc)

| id | Grupo | Subtítulo | hue | Tipo | Rodada | Prior. | Faixas | Já coberto |
|---|---|---|---|---|---|---|---|---|
| t-au | Aborígene australiano | Didgeridoo, bastões e paisagem do deserto | 18 | novo | 2 | média | 6-10 | não |
| t-ha | Havaí | Slack-key, ukulele, steel guitar e lagoas | 190 | novo | 2 | média | 6-10 | não |
| t-po | Polinésia e Maori | Tambores do Taiti, pūoro Maori e sopros de concha | 170 | novo | 2 | média | 6-10 | não |

### Europa (lacunas) (tc-eu)

| id | Grupo | Subtítulo | hue | Tipo | Rodada | Prior. | Faixas | Já coberto |
|---|---|---|---|---|---|---|---|---|
| t-pt | Portugal e Galícia | Guitarra portuguesa, fado instrumental e gaita galega | 145 | novo | 2 | média | 6-10 | não |
| t-gb | Inglaterra, Gales e Bretanha | Morris dance, harpa galesa e bombarde bretã | 160 | novo | 2 | média | 6-10 | parcial (Irlanda e Escócia em t-ir; Renascença em t-med) |
| t-bl | Finlândia, Báltico e Sámi | Kantele, kokle e paisagens do norte | 155 | novo | 3 | baixa | 4-6 | parcial (t-nr) |
| t-pl | Polônia e Boêmia | Mazurca, polonaise, dumka e danças eslavas | 135 | novo | 3 | baixa | 4-6 | parcial (clássico em t-cla e t-ru) |

### Lugares e culturas (existente) (tc-fr)

| id | Grupo | Subtítulo | hue | Tipo | Rodada | Prior. | Faixas | Já coberto |
|---|---|---|---|---|---|---|---|---|
| t-br | Brasil instrumental | Choro, violão e bandolim | 120 | reforco | 1 | alta | +4 a +6 | parcial (6 faixas, quase só Pixinguinha) |
| t-cn | China | Erhu, guzheng e pipa | 355 | reforco | 1 | alta | +6 a +8 | parcial (5 faixas) |
| t-ia | Índia | Sitar, tabla e ragas | 25 | reforco | 2 | alta | +6 a +8 | parcial (5 faixas, só Ravi Shankar/sitar) |
| t-mx | México e América Latina | Mariachi, tango e violão | 15 | reforco | 1 | alta | +5 a +7 | parcial (5 faixas, incluindo tango) |
| t-ar | Oriente Médio | Oud, qanun e ney | 30 | reforco | 3 | média | +3 a +5 | parcial (5 faixas) |
| t-es | Espanha | Violão flamenco e guitarra clássica | 5 | reforco | 3 | média | +3 a +5 | parcial (5 faixas) |
| t-cig | Cigano e Balcãs | Violino, cimbalom e clarinete | 350 | reforco | 3 | média | +4 a +6 | parcial (5 faixas; 3 são 'Csárdás') |
| t-gr | Grécia e Mediterrâneo | Bouzouki e sirtaki | 195 | reforco | 3 | baixa | +3 a +4 | parcial (5 faixas) |
| t-ca | Ásia Central e Mongólia | Estepes e cavalaria | 35 | reforco | 3 | baixa | +2 a +4 | sim (15 faixas) |

## 4. Rodadas de execução

### Rodada 1: o que o usuário citou + o mais óbvio (20 grupos)

- **t-bsb** Samba e bossa nova (novo, alta, alvo 6-10)
- **t-bne** Nordeste: baião, forró e frevo (novo, alta, alvo 6-10)
- **t-bcp** Capoeira, berimbau e Afro-Brasil (novo, alta, alvo 6-10)
- **t-br** Brasil instrumental (reforco, alta, alvo +4 a +6)
- **t-ao** África Ocidental: kora e griots (novo, alta, alvo 6-10)
- **t-ae** Etiópia e Chifre da África (novo, alta, alvo 6-10)
- **t-as** África Austral: jazz e mbira (novo, alta, alvo 6-10)
- **t-mg** Magrebe e deserto (novo, alta, alvo 6-10)
- **t-jt** Japão tradicional (novo, alta, alvo 6-10)
- **t-cn** China (reforco, alta, alvo +6 a +8)
- **t-kr** Coreia (novo, alta, alvo 6-10)
- **t-ag** Argentina e Rio da Prata (novo, alta, alvo 6-10)
- **t-mx** México e América Latina (reforco, alta, alvo +5 a +7)
- **t-mj** México regional: son jarocho e huapango (novo, alta, alvo 6-10)
- **t-az** Pré-hispânico: Azteca e Maia (novo, média, alvo 5-8)
- **t-usa** Apalaches, bluegrass e country (novo, alta, alvo 6-10)
- **t-usn** Nova Orleans, ragtime e jazz tradicional (novo, alta, alvo 6-10)
- **t-usb** Blues, delta e gospel instrumental (novo, alta, alvo 6-10)
- **t-cd** Canadá (novo, alta, alvo 6-10)
- **t-na** Povos nativos da América do Norte (novo, alta, alvo 6-10)

### Rodada 2: demais culturas (21 grupos)

- **t-bvc** Viola caipira e sertão (novo, média, alvo 6-10)
- **t-al** África Oriental e Madagascar (novo, média, alvo 6-10)
- **t-eg** Egito e Núbia (novo, média, alvo 6-10)
- **t-id** Indonésia: gamelão javanês e balinês (novo, média, alvo 6-10)
- **t-th** Tailândia, Camboja, Laos e Mianmar (novo, média, alvo 6-10)
- **t-vn** Vietnã (novo, média, alvo 6-10)
- **t-ti** Tibete, Nepal e Himalaia (novo, média, alvo 6-10)
- **t-ia** Índia (reforco, alta, alvo +6 a +8)
- **t-an** Andes (novo, média, alvo 6-10)
- **t-co** Colômbia e Venezuela (novo, média, alvo 6-10)
- **t-cu** Cuba (novo, média, alvo 6-10)
- **t-ja** Jamaica e Caribe anglófono (novo, média, alvo 6-10)
- **t-tr** Turquia e Anatólia (novo, média, alvo 6-10)
- **t-pe** Pérsia e Irã (novo, média, alvo 6-10)
- **t-cs** Cáucaso e Armênia (novo, média, alvo 6-10)
- **t-kl** Klezmer e música judaica (novo, média, alvo 6-10)
- **t-au** Aborígene australiano (novo, média, alvo 6-10)
- **t-ha** Havaí (novo, média, alvo 6-10)
- **t-po** Polinésia e Maori (novo, média, alvo 6-10)
- **t-pt** Portugal e Galícia (novo, média, alvo 6-10)
- **t-gb** Inglaterra, Gales e Bretanha (novo, média, alvo 6-10)

### Rodada 3: lacunas, reforços e revisão (12 grupos)

- **t-afc** África Central e floresta equatorial (novo, baixa, alvo 4-6)
- **t-ph** Filipinas e arquipélago Malaio (novo, baixa, alvo 5-7)
- **t-ok** Okinawa e Ryukyu (novo, baixa, alvo 3-5)
- **t-ht** Haiti e Caribe francófono/afro (novo, baixa, alvo 3-5)
- **t-ar** Oriente Médio (reforco, média, alvo +3 a +5)
- **t-bl** Finlândia, Báltico e Sámi (novo, baixa, alvo 4-6)
- **t-pl** Polônia e Boêmia (novo, baixa, alvo 4-6)
- **t-es** Espanha (reforco, média, alvo +3 a +5)
- **t-cig** Cigano e Balcãs (reforco, média, alvo +4 a +6)
- **t-gr** Grécia e Mediterrâneo (reforco, baixa, alvo +3 a +4)
- **t-ca** Ásia Central e Mongólia (reforco, baixa, alvo +2 a +4)
- **t-cv** Cabo Verde e lusofonia africana (novo, baixa, alvo 3-5)

Rodada 3 também inclui revisão: deduplicar faixas entre grupos (uma faixa pode estar em mais de um 'tm'), renomear t-mx/t-br, fundir grupos que renderem menos de 5 faixas (t-afc, t-ok, t-ht, t-cv, t-ph) e checar vocalização (voc=1).

## 5. Ficha por grupo

### Rodada 1

#### t-bsb: Samba e bossa nova (novo, prioridade alta)

- Região: Brasil (Rio de Janeiro) | Categoria: tc-br | hue 125 | Subtítulo: Violão de João, piano de Jobim e samba-jazz
- Gêneros: bossa nova, samba-jazz, samba de gafieira, samba-canção instrumental, choro-canção
- Instrumentos: violão (batida de bossa), piano, flauta, saxofone, órgão Hammond, cuíca, pandeiro, surdo
- Obras/artistas emblemáticos:
  - Stan Getz e Charlie Byrd: Desafinado (Jazz Samba, 1962) [a]
  - Luiz Bonfá: Manhã de Carnaval [a]
  - Walter Wanderley: Summer Samba (So Nice) [a]
  - Baden Powell: Samba Triste [a]
  - Antonio Carlos Jobim: Wave (álbum instrumental, 1967) [a]
  - Antonio Carlos Jobim: Corcovado (versão instrumental) [m]
  - Moacir Santos: Coisa Nº 5 (Nanã) [a]
  - Laurindo Almeida e Bud Shank: Brazilliance (1953) [m]
- Buscas YouTube: bossa nova instrumental guitar | Jobim Wave instrumental | samba jazz instrumental 1960s | bossa nova violão instrumental | samba de gafieira instrumental
- Riscos: Quase tudo tem versão cantada: exigir 'instrumental' e conferir o vídeo. Cuidado com 'bossa nova' de lounge/lo-fi moderno (anacrônico, tom de café). Para fantasia só serve em cena urbana/porto/festa; usar com moderação.
- Já coberto: não

#### t-bne: Nordeste: baião, forró e frevo (novo, prioridade alta)

- Região: Brasil (Nordeste; Pernambuco, Paraíba, Bahia) | Categoria: tc-br | hue 100 | Subtítulo: Sanfona, rabeca, armorial e orquestra de frevo
- Gêneros: baião, forró pé-de-serra, xote, frevo de rua, maracatu de baque virado, música armorial, música de câmara nordestina
- Instrumentos: sanfona, zabumba, triângulo, rabeca, pífano, viola, alfaia, metais do frevo
- Obras/artistas emblemáticos:
  - Quinteto Armorial: Aralume (1976) [a]
  - Quinteto Armorial: Do Romance ao Galope Nordestino (1974) [a]
  - Hermeto Pascoal: Chorinho pra Ele [a]
  - Sivuca: Feira de Mangaio (instrumental) [m]
  - Dominguinhos: Lamento Sertanejo (instrumental) [m]
  - Matias da Rocha: Vassourinhas (frevo de rua) [a]
  - Luiz Gonzaga: Asa Branca (versão instrumental) [m]
  - Spok Frevo Orquestra: Spok Frevo Orquestra (álbum) [m]
- Buscas YouTube: Quinteto Armorial | música armorial rabeca pífano | frevo instrumental orquestra | baião instrumental sanfona | Hermeto Pascoal chorinho pra ele | maracatu baque virado instrumental
- Riscos: Forró/baião são majoritariamente cantados; filtrar. O Quinteto Armorial é o achado ideal para fantasia (medieval ibérico + sertão): priorizar. Frevo é muito festivo, só para festa/carnaval da cidade.
- Já coberto: não (choro está em t-br)

#### t-bcp: Capoeira, berimbau e Afro-Brasil (novo, prioridade alta)

- Região: Brasil (Bahia, Recife, Rio) | Categoria: tc-br | hue 145 | Subtítulo: Berimbau, atabaque e tambores de terreiro
- Gêneros: toques de capoeira (Angola, São Bento Grande, Regional), candomblé (toques instrumentais de atabaque), afoxé/ijexá, maracatu, percussão brasileira de câmara
- Instrumentos: berimbau, atabaque, pandeiro, agogô, caxixi, reco-reco, cuíca
- Obras/artistas emblemáticos:
  - Naná Vasconcelos: Africadeus (1972) [a]
  - Egberto Gismonti e Naná Vasconcelos: Dança das Cabeças (ECM, 1977) [a]
  - Baden Powell: Berimbau (versão instrumental) [a]
  - Egberto Gismonti: Frevo [m]
  - Mestre Bimba: Curso de Capoeira Regional (1962) [m] (contém cantos)
  - Toques de berimbau: São Bento Grande / Angola / Iúna (instrumental) [m] (gravações de academias; padronizar busca)
  - Pierre Verger / gravações de terreiro: Toques de atabaque do Candomblé (Ketu) [b] (uso respeitoso; só toques, sem cantos rituais)
  - Marlui Miranda: Ihú, Todos os Sons (1995) [m] (mistura de vozes indígenas)
- Buscas YouTube: berimbau solo toque de capoeira instrumental | capoeira berimbau atabaque pandeiro instrumental | Naná Vasconcelos berimbau | Egberto Gismonti Naná Vasconcelos Dança das Cabeças | atabaque toque ijexá instrumental | Brazilian percussion berimbau ambience
- Riscos: Capoeira costuma ter coro e ladainha; buscar 'toque' ou 'solo'. Candomblé é religião viva: usar só como som de ambiente/percussão, sem cantos de orixás. Cuidado com 'capoeira' de academia com música eletrônica.
- Já coberto: não

#### t-br: Brasil instrumental (reforco, prioridade alta)

- Região: Brasil (Rio de Janeiro) | Categoria: tc-fr | hue 120 | Subtítulo: Choro, violão e bandolim
- Gêneros: choro, choro-canção instrumental, tango brasileiro, valsa brasileira, violão brasileiro e erudito
- Instrumentos: bandolim, cavaquinho, violão de sete cordas, flauta, clarinete, pandeiro, bandolim de dez cordas
- Obras/artistas emblemáticos:
  - Waldir Azevedo: Brasileirinho (cavaquinho) [a]
  - Waldir Azevedo: Delicado [a]
  - Jacob do Bandolim: Noites Cariocas [a]
  - Jacob do Bandolim: Vibrações [a]
  - Ernesto Nazareth: Odeon [a]
  - Zequinha de Abreu: Tico-Tico no Fubá [a]
  - Garoto: Gente Humilde [a]
  - Heitor Villa-Lobos: Prelúdio nº 1 (violão) [a]
- Buscas YouTube: choro instrumental brasileiro | Waldir Azevedo Brasileirinho | Jacob do Bandolim | Ernesto Nazareth Odeon piano | Villa-Lobos Prelúdio 1
- Riscos: Pixinguinha já está bem representado (5 de 6 faixas): variar com Jacob, Waldir, Nazareth, Garoto e violão erudito.
- Já coberto: parcial (6 faixas, quase só Pixinguinha)

#### t-ao: África Ocidental: kora e griots (novo, prioridade alta)

- Região: Mali, Senegal, Gâmbia, Guiné, Burkina Faso | Categoria: tc-af | hue 40 | Subtítulo: Kora, balafon, ngoni e djembé do Mali, Senegal e Guiné
- Gêneros: música mandinga (griot), kora instrumental, blues do deserto/Mali, música de balafon, percussão de djembé, fula (flauta peul)
- Instrumentos: kora, balafon, ngoni, kamele ngoni, djembé, dunun, flauta peul, guitarra malinesa
- Obras/artistas emblemáticos:
  - Toumani Diabaté: Jarabi [a]
  - Toumani Diabaté e Ballaké Sissoko: New Ancient Strings (1999) [a]
  - Ballaké Sissoko e Vincent Segal: Chamber Music (2009, kora e violoncelo) [a]
  - Ballaké Sissoko: Tomora [m]
  - Ali Farka Touré e Toumani Diabaté: In the Heart of the Moon (2005) [a] (alguns trechos com voz)
  - Catrin Finch e Seckou Keita: Clychau Dibon (harpa e kora) [a] (de Gales/Senegal)
  - Sidiki Diabaté: Kora (álbum) [m]
  - Mamady Keïta: Mogobalu / Wassolon (djembé) [m]
- Buscas YouTube: kora instrumental Toumani Diabaté | Ballaké Sissoko kora | balafon solo Mali | djembe ensemble traditional | West African kora meditation | musique mandingue kora instrumentale
- Riscos: Muita música do Mali é cantada (Ali Farka, Salif Keita); preferir kora solo/duo. Evitar 'afrobeat/afro house' moderno. Kora combina com elfos/viagem/aldeia; djembé combina com tribos/ritual: cuidar com estereótipo 'África = tambor'.
- Já coberto: não

#### t-ae: Etiópia e Chifre da África (novo, prioridade alta)

- Região: Etiópia, Eritreia | Categoria: tc-af | hue 55 | Subtítulo: Ethio-jazz, krar, masenqo e begena
- Gêneros: ethio-jazz, música tradicional azmari, música sacra begena, tizita instrumental, Ethiopiques
- Instrumentos: krar, masenqo, begena (harpa), washint (flauta), kebero, saxofone etíope, vibrafone
- Obras/artistas emblemáticos:
  - Mulatu Astatke: Yègellé Tezeta [a]
  - Mulatu Astatke: Netsanet [m]
  - Hailu Mergia e Dahlak Band: Tche Belew [a]
  - Alemu Aga: Ethiopiques 14: The Harp of God (begena) [a]
  - Getatchew Mekurya: Ethiopiques 7: The Negus of Ethiopian Sax [a]
  - Girma Bèyènè e Akalé Wubé: Mistakes on Purpose (álbum) [m]
- Buscas YouTube: Mulatu Astatke Yegelle Tezeta | Ethiopiques instrumental | begena Ethiopian harp | krar Ethiopian lyre | Hailu Mergia Tche Belew | ethio-jazz 1970s instrumental
- Riscos: Ethio-jazz é anos 1970 (vibrafone, órgão): bom para mistério, mercados do deserto e viagens, não para medieval 'puro'. Begena é música sacra: boa para templos e vigílias.
- Já coberto: não

#### t-as: África Austral: jazz e mbira (novo, prioridade alta)

- Região: África do Sul, Zimbábue, Moçambique, Botsuana | Categoria: tc-af | hue 25 | Subtítulo: Mbira, marimba, piano de Abdullah Ibrahim e metais de Masekela
- Gêneros: jazz sul-africano, mbira shona, marimba zimbabuana, maskandi instrumental, township jazz, kwela (pennywhistle)
- Instrumentos: mbira (kalimba/dzavadzimu), marimba, pennywhistle, violão maskandi, saxofone, piano, trompete
- Obras/artistas emblemáticos:
  - Abdullah Ibrahim (Dollar Brand): Mannenberg [a]
  - Hugh Masekela: Grazing in the Grass [a]
  - Bheki Mseleku: Celebration (1992) [a]
  - Moses Molelekwa: Genesis (1998) [m]
  - Winston Mankunku Ngozi: Yakhal' Inkomo [a]
  - Ephat Mujuru: The Spirit Is Your Own (mbira) [m]
  - Dumisani Maraire: Mbira Music of Zimbabwe [m]
  - Spokes Mashiyane: Ace Pennywhistle Kwela (compilação) [m]
- Buscas YouTube: mbira Zimbabwe instrumental | mbira dzavadzimu traditional | Abdullah Ibrahim Mannenberg | South African jazz instrumental | kwela pennywhistle | marimba Zimbabwe ensemble
- Riscos: Muita música sul-africana tem coro (Ladysmith) ou é pop/house moderno (amapiano): filtrar. Mbira é o som mais 'fantasia' (cristalino, ritual, espiritual); jazz serve para cidades mais modernas.
- Já coberto: não

#### t-mg: Magrebe e deserto (novo, prioridade alta)

- Região: Marrocos, Argélia, Tunísia, Saara | Categoria: tc-af | hue 35 | Subtítulo: Gnawa, rhaita de Jajouka, oud tunisiano e guitarra tuaregue
- Gêneros: gnawa (guimbri e crótalos), música sufi/andaluza instrumental, música de Jajouka, oud de câmara (ECM), blues tuaregue (Tamasheq), chaabi instrumental
- Instrumentos: guimbri/sintir, qraqeb (castanholas de ferro), rhaita (oboé), oud, qanun, bendir, tbal, guitarra tuaregue
- Obras/artistas emblemáticos:
  - Master Musicians of Joujouka: Brian Jones Presents the Pipes of Pan at Joujouka (1971) [a]
  - Anouar Brahem: Astrakan Café [a]
  - Anouar Brahem: Le Pas du Chat Noir [m]
  - Hamza El Din: Escalay (The Water Wheel) [a] (oud núbio; cantos leves)
  - Maâlem Mahmoud Guinia: Colours of the Night (gnawa) [m] (coro e canto)
  - Bombino: Agadez / Nomad (guitarra tuaregue) [m] (há voz)
  - Simon Shaheen: Blue Flame / Taqasim [m]
- Buscas YouTube: gnawa guimbri instrumental | Joujouka rhaita | Anouar Brahem oud ECM | Moroccan oud instrumental | Tuareg desert guitar instrumental | bendir qraqeb desert ambience
- Riscos: Gnawa e blues tuaregue têm voz; limitar. Evitar 'arabian night' genérico de produção. Combina com desertos, bazares, caravanas; sobreposição leve com t-ar (oud árabe).
- Já coberto: parcial (oud árabe em t-ar)

#### t-jt: Japão tradicional (novo, prioridade alta)

- Região: Japão | Categoria: tc-as | hue 348 | Subtítulo: Shamisen, biwa, koto, gagaku e flauta shinobue
- Gêneros: tsugaru shamisen, gagaku (corte imperial), koto de câmara (Miyagi), biwa (heike), minyo instrumental, música ryukyu (Okinawa), taiko festivo (matsuri)
- Instrumentos: shamisen, koto, shakuhachi, biwa, shinobue, sho, hichiriki, wadaiko, sanshin
- Obras/artistas emblemáticos:
  - Yoshida Brothers: Rising [a]
  - Yoshida Brothers: Storm [a]
  - Michio Miyagi: Haru no Umi (Mar da Primavera) [a]
  - Tradicional (gagaku): Etenraku [a]
  - Takahashi Chikuzan: Tsugaru Jongara Bushi [a]
  - Kitaro: Silk Road (Kōkō) [a] (sintetizador)
  - Hidejiro Agatsuma: Tsugaru shamisen (álbuns) [m]
  - Tsuruta Kinshi: Heike Monogatari (biwa) [m] (narração cantada)
- Buscas YouTube: tsugaru shamisen instrumental | gagaku etenraku | Miyagi Michio haru no umi | satsuma biwa instrumental | shinobue matsuri flute | Japanese traditional instrumental samurai
- Riscos: t-jp já tem 46 faixas, mas misturando anime/games; as lacunas são shamisen, gagaku, biwa e Okinawa. Evitar 'wagakki' de J-rock cantado e 'Japanese lo-fi'. Tsuru no Sugomori/Sakura/Rokudan já existem: não repetir.
- Já coberto: parcial (koto e shakuhachi presentes em t-jp)

#### t-cn: China (reforco, prioridade alta)

- Região: China | Categoria: tc-fr | hue 355 | Subtítulo: Erhu, guzheng e pipa
- Gêneros: guqin (corte e literatos), guzheng/pipa de concerto, jiangnan sizhu, dizi e xiao (flautas), ópera de Pequim (percussão e jinghu), hulusi (Yunnan), guofeng instrumental
- Instrumentos: guqin, guzheng, pipa, erhu, dizi, xiao, hulusi, sheng, yangqin, gongs e tambores de ópera
- Obras/artistas emblemáticos:
  - Guan Pinghu: Liu Shui (Água corrente, guqin) [a]
  - Tradicional (China): Ping Sha Luo Yan (Gansos pousando na areia, pipa) [a]
  - Tradicional (China): Han Gong Qiu Yue (Lua de outono no palácio Han) [a]
  - Tradicional (China): Mu Ge (Canção do Pastor, dizi) [m]
  - He Zhanhao e Chen Gang: Butterfly Lovers (Concerto para Violino) [a]
  - Tan Dun: Crouching Tiger, Hidden Dragon: trilha instrumental [m] (há vozes em algumas faixas)
  - Tradicional (China): Yang Guan San Die (guqin/xiao) [m]
  - Tradicional (China): Jiangnan Sizhu / Zi Zhu Diao [m]
- Buscas YouTube: guqin traditional music Guan Pinghu | dizi flute traditional instrumental | pipa solo traditional | guzheng instrumental ancient | Chinese traditional music instrumental wuxia | 古琴 流水 | 琵琶 平沙落雁 | 笛子 牧歌
- Riscos: Fortíssimo viés de 'chinese relaxing music' de baixa qualidade e IA; priorizar intérpretes nomeados. Distinguir Han/wuxia (guqin, dizi) de Mongólia/estepes (já em t-ca). Existem 5 faixas: ampliar para 11-13.
- Já coberto: parcial (5 faixas)

#### t-kr: Coreia (novo, prioridade alta)

- Região: Coreia (Joseon, Silla, Goryeo) | Categoria: tc-as | hue 335 | Subtítulo: Gayageum, geomungo, samulnori e música de corte
- Gêneros: gugak instrumental, sanjo, jeongak (música de corte), jongmyo jeryeak (rituais reais), samulnori, nongak, sinawi, gugak contemporâneo
- Instrumentos: gayageum, geomungo, haegeum, daegeum, piri, taepyeongso, janggu, kkwaenggwari, jing, buk
- Obras/artistas emblemáticos:
  - Hwang Byungki: Chimhyangmu (Dança do Aroma da Fragrância) [a]
  - Kim Juk-pa: Gayageum Sanjo [m]
  - Samulnori Hanullim / Kim Duk-soo: Samulnori (gravação original) [a]
  - Tradicional (Coreia): Jongmyo Jeryeak (música de ritual real, Patrimônio UNESCO) [a]
  - Tradicional (Coreia): Sujecheon (piri e daegeum) [m]
  - Kim Yun-deok: Geomungo Sanjo [m]
  - Lee Saeng-kang: Daegeum Sanjo [m]
  - Park Jiha: Communion (2018) [m] (contemporâneo)
- Buscas YouTube: gayageum sanjo traditional | Hwang Byungki gayageum | Jongmyo Jeryeak royal ritual music | samulnori Kim Duk Soo | geomungo instrumental | gugak instrumental traditional Korean | 가야금 산조 | 황병기 침향무
- Riscos: Cuidado com K-drama/K-OST 'sageuk' pop (com voz) e com 'Korean traditional relaxing' de IA. Jongmyo Jeryeak é lento e solene, perfeito para cortes e rituais. Samulnori é muito energético e se sobrepõe a t-per no clima.
- Já coberto: não

#### t-ag: Argentina e Rio da Prata (novo, prioridade alta)

- Região: Argentina, Uruguai, Paraguai | Categoria: tc-la | hue 5 | Subtítulo: Tango, milonga, zamba e harpa paraguaia
- Gêneros: tango instrumental (orquestas típicas), milonga, tango nuevo, zamba e chacarera (folclore), candombe, harpa paraguaia, violão clássico latino-americano
- Instrumentos: bandoneón, violino, piano, contrabaixo, violão, harpa paraguaia, bombo legüero, charango (norte)
- Obras/artistas emblemáticos:
  - Astor Piazzolla: Adiós Nonino [a]
  - Astor Piazzolla: Milonga del Ángel [a]
  - Astor Piazzolla: Verano Porteño [a]
  - Osvaldo Pugliese: La Yumba [a]
  - Aníbal Troilo: Quejas de Bandoneón [m]
  - Ángel Villoldo: El Choclo (versão instrumental) [a]
  - Carlos Gardel: Por una Cabeza (versão instrumental) [a]
  - Gato Barbieri: Last Tango in Paris (trilha) [a]
  - Agustín Barrios Mangoré: La Catedral [a]
  - Félix Pérez Cardozo: Pájaro Campana (harpa paraguaia) [a]
- Buscas YouTube: tango instrumental orquesta típica | Piazzolla Adiós Nonino | Pugliese La Yumba | milonga instrumental bandoneón | Barrios La Catedral guitarra | Pájaro Campana arpa paraguaya | zamba chacarera instrumental guitarra
- Riscos: Piazzolla 'Oblivion', 'Libertango' e 'La Cumparsita' já em t-mx: não repetir. Tango é urbano/anos 1900; para fantasia serve em cidades, bailes e noir. Cuidado com 'electro tango' (Gotan Project).
- Já coberto: parcial (tango em t-mx: 3 faixas)

#### t-mx: México e América Latina (reforco, prioridade alta)

- Região: México | Categoria: tc-fr | hue 15 | Subtítulo: Mariachi, tango e violão
- Gêneros: mariachi instrumental, orquestral mexicano (nacionalista), valsa mexicana, violão e música de câmara, Mexican spanish guitar (Rodrigo y Gabriela)
- Instrumentos: trompete, violino, vihuela, guitarrón, violão, orquestra, marimba chiapaneca
- Obras/artistas emblemáticos:
  - Mariachi Vargas de Tecalitlán: El Son de la Negra (instrumental) [a]
  - Mariachi Vargas de Tecalitlán: Las Abejas [m]
  - Rodrigo y Gabriela: Tamacun [a]
  - Juventino Rosas: Sobre las Olas (valsa) [a]
  - Manuel M. Ponce: Estrellita (violino/violão) [m]
  - Silvestre Revueltas: Sensemayá [a]
  - Silvestre Revueltas: La Noche de los Mayas [m]
  - Carlos Chávez: Sinfonía India [m]
- Buscas YouTube: mariachi instrumental | Mariachi Vargas de Tecalitlán instrumental | Revueltas Sensemayá | Rodrigo y Gabriela Tamacun | Juventino Rosas Sobre las olas | marimba chiapaneca instrumental
- Riscos: Hoje o grupo mistura México + tango. Sugestão (revisão rodada 3): renomear para 'México' e deslocar tango para t-ag. Mariachi tem muita voz: manter versões instrumentais.
- Já coberto: parcial (5 faixas, incluindo tango)

#### t-mj: México regional: son jarocho e huapango (novo, prioridade alta)

- Região: Veracruz, Huasteca, norte do México, Texas | Categoria: tc-la | hue 10 | Subtítulo: Arpa jarocha, jarana, huapango e acordeão norteño
- Gêneros: son jarocho instrumental, huapango huasteco, música norteña/conjunto, música de banda sinaloense, marimba
- Instrumentos: arpa jarocha, jarana, requinto jarocho, violín huasteco, jarana huasteca, acordeón, bajo sexto, tarima
- Obras/artistas emblemáticos:
  - José Pablo Moncayo: Huapango (orquestral) [a]
  - Flaco Jiménez: Viva Seguín (acordeão Tex-Mex) [m]
  - Los Camperos de Valles: Huapango huasteco (instrumental) [m]
  - Tradicional (Veracruz): El Colás (arpa jarocha) [m]
  - Mono Blanco: Son jarocho instrumental [m]
  - Banda El Recodo: La Mesa del Rincón / marchas instrumentais [b] (banda militar; alguns com voz)
  - Los Folkloristas: La Bamba (instrumental) [b] (vocal)
  - Ry Cooder: Paris, Texas (trilha) [a] (slide guitar, cruza com t-fa)
- Buscas YouTube: son jarocho instrumental arpa | huapango huasteco instrumental violin | Huapango Moncayo | bajo sexto acordeon instrumental | Mexican folk instrumental traditional
- Riscos: Muito vocal e festivo; difícil achar instrumental no gênero huapango (falsete). O orquestral 'Huapango' de Moncayo é o âncora. Boa para taverna/campo em cenário de 'faroeste mexicano'.
- Já coberto: não

#### t-az: Pré-hispânico: Azteca e Maia (novo, prioridade média)

- Região: Mesoamérica (México, Guatemala, Yucatán) | Categoria: tc-la | hue 355 | Subtítulo: Flautas de barro, huehuetl, ocarinas e caracóis
- Gêneros: música ritual pré-hispânica (reconstruída), orquestral inspirado em Mesoamérica, percussão ritual, flautas de barro
- Instrumentos: huehuetl, teponaztli, flautas de barro (múltiplas), ocarinas, caracol (concha-trompa), ayoyotes, sonajas, apito da morte (novidade)
- Obras/artistas emblemáticos:
  - Carlos Chávez: Xochipilli: An Imagined Aztec Music [a]
  - James Horner: Apocalypto (trilha, 2006) [a]
  - Xavier Quijas Yxayotl: Aztec flutes (álbuns) [m]
  - Silvestre Revueltas: La Noche de los Mayas [a]
  - Tribu: Ritual precolombino (gravações) [b]
- Buscas YouTube: Aztec flute instrumental traditional | huehuetl teponaztli drumming | Mayan ocarina ceremonial music | Xavier Quijas Yxayotl | Apocalypto Horner score | pre-Hispanic Mexico ritual instrumental
- Riscos: O MAIOR risco do plano: o que há de 'música azteca' no YouTube é quase só mix new age, 'Aztec death whistle' (novidade) e IA, nada comprovadamente histórico. Aceitar apenas obras de compositores (Chávez, Revueltas, Horner) e artistas nomeados; aviso explícito na ficha. Considerar não criar o grupo se render <5 faixas.
- Já coberto: não

#### t-usa: Apalaches, bluegrass e country (novo, prioridade alta)

- Região: EUA (Apalaches, Kentucky, Tennessee, Virgínia) | Categoria: tc-na | hue 205 | Subtítulo: Banjo, fiddle, violão e serra enevoada
- Gêneros: bluegrass, old-time fiddle, música dos Apalaches, country instrumental (finger-picking), música do Civil War (Americana)
- Instrumentos: banjo de cinco cordas, fiddle, dobro, bandolim, violão flatpick, contrabaixo, dulcimer dos Apalaches
- Obras/artistas emblemáticos:
  - Flatt & Scruggs: Foggy Mountain Breakdown [a]
  - Eric Weissberg e Steve Mandell: Dueling Banjos [a]
  - Jay Ungar e Molly Mason: Ashokan Farewell [a]
  - Yo-Yo Ma, Edgar Meyer e Mark O'Connor: Appalachia Waltz [a]
  - Béla Fleck: Whitewater [m]
  - Doc Watson: Black Mountain Rag [m]
  - Chet Atkins: Mr. Sandman [m]
  - Aaron Copland: Appalachian Spring (Suíte) [a]
- Buscas YouTube: bluegrass instrumental banjo | old-time fiddle tunes Appalachian | Appalachia Waltz Yo-Yo Ma | Ashokan Farewell | Foggy Mountain Breakdown | Appalachian dulcimer instrumental
- Riscos: Sobreposição parcial com t-fa (faroeste) e t-ir (violino celta): diferenciar por banjo/dobro. Evitar 'country rock' cantado e 'cowboy lo-fi'. Cuidado com 'Dueling Banjos' (conotação do filme Deliverance) — manter como opção opcional.
- Já coberto: não

#### t-usn: Nova Orleans, ragtime e jazz tradicional (novo, prioridade alta)

- Região: EUA (Louisiana, Mississippi, Missouri) | Categoria: tc-na | hue 215 | Subtítulo: Dixieland, second line, ragtime e piano de bordel
- Gêneros: Dixieland, ragtime, brass band de Nova Orleans (second line), jazz de Nova Orleans (1920s), piano stride, funeral march jazz
- Instrumentos: trompete/cornetim, clarinete, trombone, banjo, tuba/sousafone, piano, bateria de marcha
- Obras/artistas emblemáticos:
  - Scott Joplin: The Entertainer [a]
  - Scott Joplin: Maple Leaf Rag [a]
  - Jelly Roll Morton: King Porter Stomp [a]
  - Louis Armstrong e seus Hot Five: Potato Head Blues [a]
  - Louis Armstrong e seus Hot Five: West End Blues [a]
  - Sidney Bechet: Petite Fleur [a]
  - Professor Longhair: Tipitina [m] (piano; há voz em versões)
  - Preservation Hall Jazz Band: When the Saints Go Marching In [a]
  - Original Dixieland Jazz Band: Tiger Rag [a]
- Buscas YouTube: New Orleans jazz instrumental Dixieland | ragtime piano Scott Joplin | brass band second line instrumental | Preservation Hall Jazz Band | Louis Armstrong Hot Five instrumental | jazz funeral march New Orleans
- Riscos: Anacronismo forte (1900-1930), adequado para cenários steampunk, 'Gilded Age', cassinos e boates; em fantasia medieval só para cenas leves ou 'cidade-porto'. Armstrong tem muitos títulos cantados: escolher só instrumentais.
- Já coberto: não

#### t-usb: Blues, delta e gospel instrumental (novo, prioridade alta)

- Região: EUA (Delta do Mississippi, Texas, Chicago) | Categoria: tc-na | hue 235 | Subtítulo: Slide, harmônica, órgão e espiritual sem palavras
- Gêneros: blues instrumental, delta blues (slide), Texas blues, soul instrumental, gospel instrumental/organ, spirituals instrumentais
- Instrumentos: violão slide, guitarra elétrica, harmônica, órgão Hammond, piano de bar, resonator, washboard
- Obras/artistas emblemáticos:
  - Blind Willie Johnson: Dark Was the Night, Cold Was the Ground [a] (gemido sem palavras; Voyager)
  - Booker T. & the M.G.'s: Green Onions [a]
  - Freddie King: Hide Away [a]
  - Stevie Ray Vaughan: Riviera Paradise [a]
  - Sonny Terry e Brownie McGhee: Hootin' the Blues (harmônica) [m]
  - Ry Cooder: Paris, Texas (trilha) [a]
  - Mississippi Fred McDowell: slide instrumentals [m] (alguma voz)
- Buscas YouTube: blues instrumental slide guitar | Delta blues instrumental | harmonica blues instrumental | gospel organ instrumental Hammond | spiritual instrumental guitar | Texas blues instrumental
- Riscos: Gospel instrumental é raro e as versões 'instrumental worship' são cristãs modernas (cuidado com tom); preferir spirituals/hinos em órgão ou slide. Blues cantado deve ser filtrado; vários 'instrumental' são backing tracks.
- Já coberto: não

#### t-cd: Canadá (novo, prioridade alta)

- Região: Canadá (Nova Escócia, Québec, Prairies, Terra Nova) | Categoria: tc-na | hue 225 | Subtítulo: Rabeca de Cape Breton, Québec, voyageurs e Métis
- Gêneros: Cape Breton fiddle, música tradicional franco-canadense (quadrille, reel), Red River Jig (Métis), música de Terra Nova, trilhas de paisagem canadense
- Instrumentos: fiddle, gaita-de-foles, piano de acompanhamento, pés (podorythmie), acordeão diatônico, bodhran, bandolim, harpa celta
- Obras/artistas emblemáticos:
  - Buddy MacMaster: Judique on the Floor / Cape Breton Fiddle [m]
  - Natalie MacMaster: Fit as a Fiddle (1993) [m]
  - Ashley MacIsaac: Devil in the Kitchen [m]
  - Jean Carignan: Reel de Montréal / Violoneux du Québec [m]
  - Andy DeJarlis: Red River Jig / Drops of Brandy [m]
  - Don Messer: Don Messer's Jubilee (reels e jigs) [m]
  - Tradicional (Québec): Reel Saint-Antoine [m]
- Buscas YouTube: Cape Breton fiddle instrumental | Québec traditional fiddle reel podorythmie | Red River Jig Métis fiddle | Natalie MacMaster fiddle | voyageur traditional instrumental | Newfoundland traditional instrumental
- Riscos: Cape Breton soa quase idêntico ao celta (t-ir): diferenciar pelo piano e pelo 'drive' do arco. Música indígena canadense (Inuit, Cree) é majoritariamente vocal/ritual: respeitar e evitar cantos sagrados; usar flauta/tambor só em arranjos públicos.
- Já coberto: parcial (celta em t-ir)

#### t-na: Povos nativos da América do Norte (novo, prioridade alta)

- Região: EUA e Canadá (Plains, Sudoeste, Subártico) | Categoria: tc-na | hue 210 | Subtítulo: Flauta nativa, tambor e paisagem aberta
- Gêneros: flauta nativa (Native American flute), música de paisagem (new age de raiz), trilha cinematográfica 'frontier', tambor e chocalho (instrumental)
- Instrumentos: flauta nativa (cedro), tambor de moldura, chocalho, flauta de osso, violino mestiço (Métis)
- Obras/artistas emblemáticos:
  - R. Carlos Nakai: Canyon Trilogy (1989) [a]
  - R. Carlos Nakai: Earth Spirit (1987) [a]
  - R. Carlos Nakai e Peter Kater: Migration (1991) [m]
  - Douglas Spotted Eagle: Sacred Feelings (flauta) [m]
  - Mary Youngblood: Beneath the Raven Moon (1997) [m]
  - Kevin Locke: The Flash of the Mirror (1996) [m]
  - John Barry: Dances with Wolves (tema principal, 1990) [a]
- Buscas YouTube: R. Carlos Nakai Native American flute | Native American flute instrumental | Navajo Hopi traditional instrumental | Plains flute love flute | Dances with Wolves John Barry theme
- Riscos: Território de 'nativo estilizado' e playlists 'Native American meditation' com IA; usar artistas nativos (Nakai, Youngblood, Locke). Evitar cantos e powwow (ritual). Último dos Moicanos já está em t-cin/t-ir. Ainda há debate sobre 'índio de cinema': preferir autores indígenas.
- Já coberto: parcial (trilhas de cinema sobre o tema em t-cin)

### Rodada 2

#### t-bvc: Viola caipira e sertão (novo, prioridade média)

- Região: Brasil (Sudeste/Centro-Oeste rural) | Categoria: tc-br | hue 85 | Subtítulo: Viola de dez cordas, moda de viola e sertão
- Gêneros: viola caipira instrumental, pagode de viola, toada, moda de viola (instrumental), música pantaneira
- Instrumentos: viola caipira, violão, sanfona, rabeca, gaita-de-boca
- Obras/artistas emblemáticos:
  - Tião Carreiro e Pardinho: Pagode em Brasília [a]
  - Almir Sater: Tocando em Frente (instrumental) [m]
  - Almir Sater: Instrumental (álbum) [m]
  - Ivan Vilela: Paisagens (viola caipira) [m]
  - Renato Andrade: viola caipira mineira (álbum) [m]
  - Roberto Corrêa: viola caipira (álbum) [m]
- Buscas YouTube: viola caipira instrumental | pagode de viola instrumental | Ivan Vilela viola caipira | Almir Sater instrumental | viola caipira solo
- Riscos: Duplas sertanejas são cantadas: muitos resultados inúteis. Ótima para estrada/rancho/faroeste brasileiro; boa alternativa ao western de t-fa.
- Já coberto: não

#### t-al: África Oriental e Madagascar (novo, prioridade média)

- Região: Quênia, Tanzânia, Uganda, Burundi, Madagascar, Zanzibar | Categoria: tc-af | hue 15 | Subtítulo: Valiha, ilimba, adungu e tambores de Burundi
- Gêneros: música de valiha (Madagascar), tambores reais do Burundi, ilimba/mbira da Tanzânia, adungu e endongo (Uganda), taarab instrumental
- Instrumentos: valiha, marovany, ilimba, adungu, nyatiti, tambores ingoma, oud/qanun do taarab
- Obras/artistas emblemáticos:
  - Rajery: Sandrazafy / Voky (álbuns de valiha) [m]
  - Justin Vali: Valiha (álbum) [m]
  - Les Tambourinaires du Burundi: Drummers of Burundi (gravações Real World) [a]
  - Hukwe Zawose: Chibite (ilimba) [m] (há vozes)
  - Samite of Uganda: Pamoja (flauta/kalimba) [m]
  - Culture Musical Club of Zanzibar: taarab instrumental [b]
- Buscas YouTube: valiha Madagascar instrumental | Drummers of Burundi | Hukwe Zawose ilimba | adungu harp Uganda | East African thumb piano instrumental
- Riscos: Acervo menor e mais irregular: boa parte é vocal ou 'world fusion'. Baixa certeza em vários títulos: validar no YouTube antes. Valiha é muito bonita e tipicamente 'estranha/lunar' (Austronésia na África).
- Já coberto: não

#### t-eg: Egito e Núbia (novo, prioridade média)

- Região: Egito, Núbia, Sudão | Categoria: tc-af | hue 48 | Subtítulo: Piano de Khairat, oud núbio, percussão e Aida
- Gêneros: música clássica egípcia, música núbia, percussão baladi/saidi, orquestral 'orientalista' (Aida, Saint-Saëns), trilha egípcia de fantasia
- Instrumentos: oud, qanun, nay, tabla/derbake, riq, rababa, mizmar, tamboura núbia
- Obras/artistas emblemáticos:
  - Giuseppe Verdi: Aida: Marcha Triunfal [a]
  - Camille Saint-Saëns: Concerto para Piano nº 5 'Egípcio' [a]
  - Hamza El Din: Escalay (The Water Wheel) [a]
  - Omar Khairat: Love Story (piano) [m]
  - Jerry Goldsmith: A Múmia: 'Imhotep' (trilha de 1999) [m]
  - Hossam Ramzy e Phil Thornton: Immortal Pharaoh [m]
  - Fathy Salama: Egyptian Jazz [b]
  - Omar Faruk Tekbilek: Whirling (ney, ud) [m]
- Buscas YouTube: ancient Egypt ambient instrumental authentic | Egyptian oud instrumental | Nubian oud Hamza El Din | Omar Khairat piano | Aida triumphal march | Egyptian ney taqsim
- Riscos: Alto risco de 'trilhas egípcias' modernas feitas por IA/new age em canais de ambient: aceitar só artistas/obras identificáveis. 'Música do antigo Egito' é reconstrução imaginária (aceitável para RPG). Verdi e Saint-Saëns reforçam o estereótipo sem voz.
- Já coberto: parcial (oud em t-ar)

#### t-id: Indonésia: gamelão javanês e balinês (novo, prioridade média)

- Região: Indonésia (Java, Bali, Sunda) | Categoria: tc-as | hue 320 | Subtítulo: Metalofones, gongos e suling
- Gêneros: gamelão javanês (lento, sagrado), gamelão balinês (rápido, gong kebyar), gamelão sundanês (suling), kecak (coro rítmico sem palavras), angklung
- Instrumentos: gamelão (saron, bonang, gender, gong ageng), kendang, suling, rebab, angklung, kacapi
- Obras/artistas emblemáticos:
  - Gamelan Sekar Jaya: Bali: Kebyar Ding (gamelão kebyar) [m]
  - Tradicional (Java): Ladrang Wilujeng / Ketawang Puspawarna (gamelão da corte, Yogyakarta) [m]
  - Tradicional (Bali): Gamelan Semar Pegulingan (música de corte) [m]
  - Tradicional (Bali): Kecak (Ramayana Monkey Chant) [a] (coro de homens, sem texto)
  - Tradicional (Sunda): Degung Sunda [m]
  - Colin McPhee: Tabuh-Tabuhan (obra com gamelão) [b]
  - Claude Debussy: Pagodes (influência gamelão) [a]
  - Michael Tenzer: Gamelan Gong Kebyar (livro e gravações) [b]
- Buscas YouTube: javanese gamelan court music | balinese gamelan semar pegulingan | gamelan degung Sunda | gamelan instrumental traditional | suling Bali flute instrumental | kecak fire dance
- Riscos: Gamelão tem muitas gravações academicas/world; escolher as de conjunto estabelecido. Kecak é vocal, mas sem palavras (uso opcional em ritual). Anacronismo irrelevante; muito evocativo para templos/ilhas misteriosas.
- Já coberto: não

#### t-th: Tailândia, Camboja, Laos e Mianmar (novo, prioridade média)

- Região: Sudeste Asiático continental | Categoria: tc-as | hue 330 | Subtítulo: Piphat, ranat, khene e saung
- Gêneros: piphat (orquestra de corte), mahori, pinpeat (Camboja), khene (Laos), saung gauk (harpa de Mianmar), hsaing waing
- Instrumentos: ranat ek, khong wong yai, pi nai (oboé), khim, khene, saung, pat waing, tro (rabeca), chapey
- Obras/artistas emblemáticos:
  - Fong Naam: Thai Classical Ensemble (série) [m]
  - Tradicional (Tailândia): Lao Duang Duen (piphat/khim) [m]
  - Tradicional (Camboja): Pinpeat ensemble (Angkor) [m]
  - Tradicional (Laos): Khene solo (Lam) [m]
  - Tradicional (Mianmar): Saung gauk (harpa birmanesa) [m]
  - Kong Nay: Cambodian Master of Chapei (vocal) [b] (vocal)
- Buscas YouTube: Thai classical music piphat | ranat ek solo | khene Laos instrumental | pinpeat Cambodia Angkor | saung gauk Burmese harp | Khmer traditional instrumental
- Riscos: Acervo menor, muito 'spa Thai' e 'Thai massage music' com sintetizador: filtrar. Boa para impérios do sudeste asiático em fantasia, templos de Angkor.
- Já coberto: não

#### t-vn: Vietnã (novo, prioridade média)

- Região: Vietnã | Categoria: tc-as | hue 325 | Subtítulo: Dan bau, dan tranh, dan nguyet e sao truc
- Gêneros: nhạc cung đình Huế (corte imperial), đàn tranh, đàn bầu (monocorda), cải lương instrumental, dân ca instrumental, música das Terras Altas (Tây Nguyên)
- Instrumentos: đàn bầu, đàn tranh, đàn nguyệt, đàn nhị, sáo trúc, t'rưng (xilofone de bambu), đàn môi, gongos de Tây Nguyên
- Obras/artistas emblemáticos:
  - Đàn bầu: Tiếng Đàn Bầu (monocorda) [m]
  - Tradicional (Vietnã): Lý Ngựa Ô (đàn tranh) [m]
  - Nguyên Lê: Tales from Vietnam (2001) [a] (fusão jazz; com vozes)
  - Tradicional (Vietnã): Nhã nhạc: corte de Huế (UNESCO) [m]
  - Tradicional (Tây Nguyên): t'rưng ensemble [m]
  - Hương Thanh: Dragonfly (instrumentos tradicionais) [b] (vocal)
- Buscas YouTube: dan bau Vietnam monochord instrumental | đàn tranh instrumental | nhã nhạc Huế royal court music | sao truc Vietnamese bamboo flute | Vietnamese traditional instrumental music
- Riscos: Baixa certeza em vários títulos (nomes vietnamitas variam): resolver na curadoria. Cuidado com 'Vietnam War' (rock de época, helicópteros) não é o tema.
- Já coberto: não

#### t-ti: Tibete, Nepal e Himalaia (novo, prioridade média)

- Região: Tibete, Nepal, Butão, Ladakh | Categoria: tc-as | hue 340 | Subtítulo: Tigelas, trompas dungchen, flautas e sarangi
- Gêneros: música de mosteiro (instrumental), flauta tibetana, música nepalesa (sarangi, madal), drone ritual, música contemporânea tibetana
- Instrumentos: dungchen (trompa longa), tigelas cantantes, flauta (gling bu), dranyen (alaúde), damaru, sarangi, madal, gongos e címbalos
- Obras/artistas emblemáticos:
  - Nawang Khechog: Tibetan Meditation Music / Rhythms of Tibetan Flute [m]
  - Tradicional (Tibete): Dungchen: trompas do mosteiro [m]
  - Tradicional (Nepal): Sarangi solo (Nepali) [m]
  - Tashi Lhunpo Monks: Tibetan Monks: Ritual Instruments [m]
  - Karma Moffett: Tibetan Singing Bowls [b]
  - Philip Glass: Kundun (trilha) [a] (orquestral com cor tibetana)
- Buscas YouTube: Tibetan flute Nawang Khechog | dungchen Tibetan horn monastery | Nepali sarangi instrumental | Tibetan dranyen lute | Himalayan monastery instrumental ambient
- Riscos: Território de 'meditação' e 'binaural' de baixa qualidade e IA; cantos de monges (vocal) devem ser evitados. Philip Glass 'Kundun' é a âncora segura (orquestral).
- Já coberto: parcial (cantos fora; ca cobre estepe)

#### t-ia: Índia (reforco, prioridade alta)

- Região: Índia (norte, sul, Rajastão) | Categoria: tc-fr | hue 25 | Subtítulo: Sitar, tabla e ragas
- Gêneros: hindustani instrumental, carnática instrumental, shehnai de cerimônia, bansuri, música do Rajastão, trilha de Bollywood instrumental (cuidado)
- Instrumentos: sitar, sarod, santoor, bansuri, sarangi, shehnai, veena, mohan veena, tabla, mridangam, violino carnático
- Obras/artistas emblemáticos:
  - Hariprasad Chaurasia: Raga Hamsadhwani / Raga Yaman (bansuri) [a]
  - Ali Akbar Khan: Raga Mishra Shivaranjani (sarod) [m]
  - Shivkumar Sharma: Call of the Valley (santoor, 1967) [a]
  - Bismillah Khan: Raga Bhairavi (shehnai) [m]
  - Vishwa Mohan Bhatt e Ry Cooder: A Meeting by the River (1993) [a]
  - L. Subramaniam: Fantasy on Vedic Chants / Spanda [m]
  - Zakir Hussain: Making Music (ECM) [m]
  - Nikhil Banerjee: Raga Charukeshi (sitar) [m]
- Buscas YouTube: bansuri Hariprasad Chaurasia | santoor Shivkumar Sharma Call of the Valley | shehnai Bismillah Khan | sarod Ali Akbar Khan raga | Carnatic violin Subramaniam | Indian classical instrumental raga
- Riscos: Hoje 5 faixas, todas de Ravi Shankar: variar instrumentos. Ragas longos (20-60 min): usar trechos ou escolher faixas de 8-15 min. Evitar Bollywood cantado e 'Indian meditation' de IA.
- Já coberto: parcial (5 faixas, só Ravi Shankar/sitar)

#### t-an: Andes (novo, prioridade média)

- Região: Peru, Bolívia, Equador, Chile, norte da Argentina | Categoria: tc-la | hue 20 | Subtítulo: Quena, zampoña, charango e ronroco
- Gêneros: huayno, sanjuanito, carnavalito, música andina instrumental, música incaica (reconstruída), folk andino em arranjo de câmara
- Instrumentos: quena, zampoña (flauta de pã), charango, ronroco, bombo, erkencho, tarka, cajón
- Obras/artistas emblemáticos:
  - Daniel Alomía Robles: El Cóndor Pasa (versão instrumental) [a]
  - Los Calchakis: Flûtes indiennes / música andina (Paris, anos 60-70) [m]
  - Los Hermanos Miño Naranjo: Sanjuanito (flauta de pã, Equador) [m]
  - Jaime Torres: Charango (álbuns) [m]
  - Gustavo Santaolalla: The Last of Us / Iguazú (ronroco) [a]
  - Inti-Illimani: Instrumentales (Inti-Illimani, compilação) [m] (maioria vocal)
  - Savia Andina: Instrumentales [b]
  - Uña Ramos: Flautas del Ande [b]
- Buscas YouTube: música andina instrumental quena zampoña | El Condor Pasa instrumental | Los Calchakis flute indienne | charango Jaime Torres | sikuris Aymara instrumental | ronroco Santaolalla
- Riscos: Estereótipo de 'busker de praça' com flauta de pã sobre playback: reconhecível, mas pode soar 'kitsch'. Preferir conjuntos nomeados e quena solo. Também bom para montanhas altas/desfiladeiros em fantasia.
- Já coberto: não (só El Cóndor Pasa implícito em 0 faixas)

#### t-co: Colômbia e Venezuela (novo, prioridade média)

- Região: Colômbia, Venezuela | Categoria: tc-la | hue 0 | Subtítulo: Cumbia, vallenato, gaitas e harpa llanera
- Gêneros: cumbia instrumental (big band), música de gaitas, vallenato instrumental, joropo (harpa llanera), bambuco/pasillo instrumental, tamborito
- Instrumentos: gaita (flauta colombiana), acordeão, caja vallenata, guacharaca, harpa llanera, cuatro, maracas, tiple, bandola
- Obras/artistas emblemáticos:
  - Lucho Bermúdez: Colombia Tierra Querida / Danza Negra (instrumental) [m]
  - Los Gaiteros de San Jacinto: Fuego de Cumbia (2008) [m] (alguma voz)
  - Pedro Elías Gutiérrez: Alma Llanera (versão instrumental) [a]
  - Juan Vicente Torrealba: Concierto en la Llanura (arpa llanera) [m]
  - Edmar Castañeda: Entre Cuerdas (harpa llanera, jazz) [m]
  - Alfredo Gutiérrez: Vallenato instrumental (acordeão) [m]
  - Gonzalo Yáñez: Bambuco/Pasillo instrumental [b]
  - Los Hermanos Zuleta: Vallenato instrumental [b] (vocal)
- Buscas YouTube: cumbia instrumental clásica Lucho Bermúdez | gaitas colombianas instrumental | arpa llanera instrumental | joropo instrumental | vallenato acordeón instrumental | pasillo bambuco instrumental
- Riscos: Mais dançante/festivo; boa para festival e taverna. Cuidado com 'cumbia moderna' (eletrônica). Vallenato quase sempre tem voz.
- Já coberto: não

#### t-cu: Cuba (novo, prioridade média)

- Região: Cuba | Categoria: tc-la | hue 355 | Subtítulo: Mambo, danzón, descarga e violão de Brouwer
- Gêneros: son cubano instrumental, danzón, mambo, descarga, cha-cha-chá, violão cubano erudito, jazz afro-cubano
- Instrumentos: tres, contrabaixo, piano montuno, bongô e congas, trompete, flauta de charanga, violino, violão
- Obras/artistas emblemáticos:
  - Pérez Prado: Mambo Nº 5 [a]
  - Pérez Prado: Cherry Pink and Apple Blossom White [a]
  - Ernesto Lecuona: Malagueña [a]
  - Ernesto Lecuona: Andalucía (The Breeze and I) [m]
  - Israel 'Cachao' López: Descargas (Cuban Jam Sessions, 1957) [a]
  - Chucho Valdés / Irakere: Bacalao con Pan [m]
  - Rubén González: Introducing... Rubén González (piano) [a]
  - Leo Brouwer: Un Día de Noviembre (violão) [a]
  - Enrique Jorrín: La Engañadora (cha-cha-chá) [m]
- Buscas YouTube: Cuban son instrumental | danzón instrumental | Cachao descargas | Lecuona Malagueña piano | Perez Prado mambo | Leo Brouwer Un dia de noviembre guitarra
- Riscos: Boa para piratas/Caribe de fantasia e cidades portuárias; mambo é do século XX e soa 'cassino'. Danzón/ Lecuona/ Brouwer ficam mais atemporais. Buena Vista Social Club é majoritariamente vocal.
- Já coberto: não

#### t-ja: Jamaica e Caribe anglófono (novo, prioridade média)

- Região: Jamaica, Trinidad e Tobago, Barbados | Categoria: tc-la | hue 125 | Subtítulo: Reggae instrumental, ska, steelpan e calypso
- Gêneros: reggae instrumental / dub (melódica), ska instrumental, rocksteady instrumental, steelpan, calypso instrumental, mento
- Instrumentos: melódica, baixo reggae, órgão, bateria one drop, steelpan, trompete e trombone de ska, violão mento, banjo de mento
- Obras/artistas emblemáticos:
  - The Skatalites: Guns of Navarone [a]
  - Augustus Pablo: King Tubby Meets Rockers Uptown [a]
  - Augustus Pablo: East of the River Nile [m]
  - Jackie Mittoo: Darker Shade of Black [m]
  - Sonny Rollins: St. Thomas (calypso jazz) [a]
  - Andy Narell: Down the Road (steelpan) [m]
  - Phase II Pan Groove: Panorama (steelband) [m]
  - Klaus Badelt / Hans Zimmer: He's a Pirate / Pirates of the Caribbean (cruzamento com t-mar) [a]
- Buscas YouTube: reggae instrumental melodica | Augustus Pablo | ska instrumental Skatalites | steelpan instrumental Trinidad | calypso instrumental | mento Jamaica instrumental
- Riscos: Reggae e dub são anacrônicos para a maioria dos mundos de fantasia, mas servem a 'ilhas tropicais', costas e festas. Steelpan é de 1930-40. Evitar versões cantadas (Marley). Alto risco de playlists 'lofi reggae'.
- Já coberto: não

#### t-tr: Turquia e Anatólia (novo, prioridade média)

- Região: Turquia, Anatólia, Império Otomano | Categoria: tc-me | hue 45 | Subtítulo: Saz, ney, kanun e marchas mehter otomanas
- Gêneros: música clássica otomana, mehter (banda militar otomana), saz / bağlama, sufi (ney, semazen), taksim, zeybek e halay instrumental
- Instrumentos: saz/bağlama, ney, kanun, oud, kemençe, davul e zurna, kös (tambores de guerra), darbuka
- Obras/artistas emblemáticos:
  - Tradicional (Turquia): Mehter Marşı (Jenissary March) — banda mehter [a]
  - Neyzen Niyazi Sayın: Ney Taksim (sufi) [m]
  - Mozart: Rondo alla Turca [a]
  - Omar Faruk Tekbilek: Ottoman Rhythm / Whirling [m]
  - Erkan Oğur: Fuad (kopuz/fretless guitar) [a]
  - Kudsi Erguner: Sufi ney (Ensemble) [m]
  - Mercan Dede: Seyahatname (eletrônico — evitar) [b]
- Buscas YouTube: mehter marşı Ottoman military band | ney taksim instrumental | bağlama saz instrumental | Ottoman classical instrumental peşrev | Turkish zurna davul | Erkan Oğur fretless
- Riscos: Mehter é fortemente 'marcha de cerco' e adequado a exércitos; ney sufi (religião) é adequado a templos. Cuidado com 'oriental chill' de DJs e com 'Turkish tourist music' genérico.
- Já coberto: parcial (oud/ney em t-ar)

#### t-pe: Pérsia e Irã (novo, prioridade média)

- Região: Irã, Pérsia histórica | Categoria: tc-me | hue 60 | Subtítulo: Santur, tar, kamancheh e setar
- Gêneros: radif (música clássica persa), dastgah instrumental, música de corte e poética sufi (instrumental), música tradicional de câmara, Azerbaijão (mugham instrumental)
- Instrumentos: santur, tar, setar, kamancheh, ney persa, tombak, daf, barbat
- Obras/artistas emblemáticos:
  - Hossein Alizadeh e Hamavayan: Raz-e No / Torkaman (câmara) [m]
  - Kayhan Kalhor: The Wind (com Erdal Erzincan) [m]
  - Kayhan Kalhor e Ali Bahrami Fard: Scattering Stars Like Dust / Silent Chants [m]
  - Mohammad Reza Shajarian: Instrumental ensemble (tar e santur) sem voz [b] (vocal)
  - Parviz Meshkatian: Dastgah Shur (santur) [m]
  - Jalal Zolfonun: Setar (câmara) [m]
  - Mohammad Reza Lotfi: Tar (radif) [b]
- Buscas YouTube: kamancheh Kayhan Kalhor | santur Persian instrumental | Persian classical radif tar | setar instrumental | Persian Empire instrumental traditional | ney Persian
- Riscos: Combina com épicos persas, Aladim/Mil e Uma Noites. Cuidado com 'Persian music for sleep' de IA e com marchas militares de filmes (300) que não são persas.
- Já coberto: parcial (oud árabe em t-ar)

#### t-cs: Cáucaso e Armênia (novo, prioridade média)

- Região: Armênia, Geórgia, Azerbaijão | Categoria: tc-me | hue 65 | Subtítulo: Duduk, zurna, kamancheh e polifonia georgiana
- Gêneros: duduk, música de câmara armênia, mugham (instrumental), polifonia georgiana (vocal, a evitar), khachaturian e dança caucasiana, danças de espada (lezginka)
- Instrumentos: duduk, zurna, dhol, kamancheh, tar, panduri, chonguri, kemenche, duduk com drone (dam)
- Obras/artistas emblemáticos:
  - Djivan Gasparyan: I Will Not Be Sad in This World (1989) [a]
  - Djivan Gasparyan e Michael Brook: Black Rock (1998) [m]
  - Aram Khachaturian: Dança da Espada (Gayane) [a]
  - Aram Khachaturian: Adagio de Spartacus e Phrygia [m]
  - Komitas: Armenian Dances (instrumental) [m]
  - Hans Zimmer: Gladiator e The Last Samurai (cruzamento, duduk) [b]
  - Gevorg Dabaghyan: Duduk / Armenian Duduk [m]
- Buscas YouTube: duduk Djivan Gasparyan | Armenian duduk instrumental | Khachaturian Sabre Dance | Caucasus traditional instrumental | zurna dhol Caucasian dance
- Riscos: Duduk é muito usado em trilhas de cinema (Gladiador) e aparece em playlists 'Armenian relaxing' com IA. Dança da Espada é quase meme: usar com cuidado.
- Já coberto: não (duduk aparece em trilhas de t-cin)

#### t-kl: Klezmer e música judaica (novo, prioridade média)

- Região: Europa Oriental (Ashkenazi), Israel, Sefarad | Categoria: tc-me | hue 75 | Subtítulo: Clarinete, violino e cimbalom de casamento
- Gêneros: klezmer (freylekhs, bulgar, doina), música sefardita instrumental, niggun instrumental, música de casamento do shtetl
- Instrumentos: clarinete, violino, acordeão, cimbalom, trompete, tuba, tsimbl, oud sefaradita
- Obras/artistas emblemáticos:
  - Giora Feidman: The Magic of Klezmer / Der Heyser Bulgar [m]
  - Itzhak Perlman: In the Fiddler's House (1995) [a]
  - Klezmatics: Possessed (instrumental) [m] (mistura voz)
  - Budowitz: Mother Tongue / Doina (klezmer) [m]
  - Andy Statman: Klezmer instrumental (clarinete e mandolim) [m]
  - John Williams: Fiddler on the Roof (A Lenda do Violinista) [m] (Violino)
- Buscas YouTube: klezmer instrumental clarinet | Giora Feidman klezmer | Itzhak Perlman In the Fiddler's House | freylekhs bulgar klezmer instrumental | Sephardic instrumental oud
- Riscos: Boa para festas de aldeia na Europa Oriental e taverna. Há grande sobreposição com 'cigano' (t-cig) e Leste Europeu (t-ru); diferenciar pelo clarinete. Música sacra judaica: respeitar.
- Já coberto: parcial (violino cigano em t-cig; leste em t-ru)

#### t-au: Aborígene australiano (novo, prioridade média)

- Região: Austrália (povos Yolŋu, Arrernte, Noongar) | Categoria: tc-oc | hue 18 | Subtítulo: Didgeridoo, bastões e paisagem do deserto
- Gêneros: yidaki/didgeridoo (instrumental), paisagem sonora do outback, trilhas australianas (cinema), música contemporânea aborígene (violoncelo/didgeridoo)
- Instrumentos: yidaki (didgeridoo), bastões de clapping, bullroarer, flauta de cana, violoncelo (William Barton)
- Obras/artistas emblemáticos:
  - William Barton: Kalkadungu / Birdsong at Dawn (didgeridoo) [m]
  - David Hudson: Didgeridoo traditional (álbuns) [m]
  - Mark Atkins: Didgeridoo Dreaming (álbuns) [m]
  - Rodney Mumbulla / Djalu Gurruwiwi: Yidaki solo (Yolŋu) [m]
  - David Page / Tiddas: Instrumentais [b]
  - Peter Sculthorpe: Earth Cry / Kakadu [m]
- Buscas YouTube: didgeridoo traditional yidaki instrumental | William Barton didgeridoo cello | Yolngu yidaki Djalu Gurruwiwi | Peter Sculthorpe Earth Cry | Aboriginal instrumental
- Riscos: O som é universalmente reconhecível. Cuidado com 'didgeridoo meditation/IA' e com música cerimonial restrita (alguns povos limitam gravações públicas); usar só artistas que publicam seus álbuns. Yothu Yindi e Gurrumul são vocais.
- Já coberto: não

#### t-ha: Havaí (novo, prioridade média)

- Região: Havaí | Categoria: tc-oc | hue 190 | Subtítulo: Slack-key, ukulele, steel guitar e lagoas
- Gêneros: ki hō'alu (slack-key), ukulele, steel guitar havaiano, hula kahiko (instrumental), música de praia e ilhas
- Instrumentos: violão slack-key, ukulele, steel guitar, ipu heke, pūniu, pahu (tambor), sinos de calabaça
- Obras/artistas emblemáticos:
  - Gabby Pahinui: Hi'ilawe / Slack Key (instrumentais) [m]
  - Ledward Kaʻapana: Slack key instrumental [m]
  - Keola Beamer: Honolulu City Lights (instrumental) [m]
  - Jake Shimabukuro: While My Guitar Gently Weeps (ukulele) [a]
  - Sol Hoʻopiʻi: Hawaiian steel guitar (1930s) [m]
  - Israel Kamakawiwo'ole: Somewhere over the Rainbow (versão instrumental) [b] (vocal; evitar)
  - Tradicional (Havaí): Hula kahiko (pahu e ipu) [b] (contém cantos)
- Buscas YouTube: slack key guitar instrumental | Hawaiian steel guitar instrumental | ukulele instrumental Jake Shimabukuro | Hawaiian traditional instrumental | ki ho'alu instrumental
- Riscos: Alto risco de 'tropical lounge' e Elvis (Blue Hawaii). Para fantasia, funciona em ilhas, vilas costeiras e festas.
- Já coberto: não

#### t-po: Polinésia e Maori (novo, prioridade média)

- Região: Polinésia (Taiti, Samoa, Tonga, Aotearoa) | Categoria: tc-oc | hue 170 | Subtítulo: Tambores do Taiti, pūoro Maori e sopros de concha
- Gêneros: tambores to'ere/pahu (Taiti), taonga pūoro (instrumentos Maori), lali (tambores de fenda de Fiji), trilhas inspiradas em Moana/Polinésia
- Instrumentos: to'ere, pahu, taonga pūoro (kōauau, pūtōrino, pūkāea), pūtātara (trompa de concha), ukulele, lali
- Obras/artistas emblemáticos:
  - Richard Nunns e Hirini Melbourne: Te Hekenga-ā-Rangi (taonga pūoro, 1994) [m]
  - Brian Flintoff: Taonga Pūoro (álbuns) [m]
  - Tradicional (Taiti): Tamure / ʻōteʻa (to'ere ensemble) [m]
  - Mark Mancina: Moana: 'Where You Are' (vocal) [b]
  - Hinewehi Mohi: Oceania (instrumentais) [b]
- Buscas YouTube: taonga pūoro Richard Nunns | Maori flute kōauau instrumental | Tahitian drums ote'a instrumental | Polynesian traditional instrumental | pūtātara Maori conch
- Riscos: Acervo de taonga pūoro é pequeno, mas muito atmosférico (sons de pássaros e vento) — ótimo para 'espiritual/mata'. Músicas de dança do Taiti são muito rítmicas e turísticas. Disney/Moana é pop com voz: evitar.
- Já coberto: não

#### t-pt: Portugal e Galícia (novo, prioridade média)

- Região: Portugal, Galícia, Astúrias | Categoria: tc-eu | hue 145 | Subtítulo: Guitarra portuguesa, fado instrumental e gaita galega
- Gêneros: fado instrumental (guitarra portuguesa), música de câmara portuguesa, gaita galega e asturiana, folk da Galícia, Música de navegadores
- Instrumentos: guitarra portuguesa, viola de fado, gaita-de-foles galega, tamboril, violão, cavaquinho, adufe
- Obras/artistas emblemáticos:
  - Carlos Paredes: Verdes Anos [a]
  - Carlos Paredes: Movimento Perpétuo [m]
  - Pedro Caldeira Cabral: Guitarra Portuguesa (álbuns) [m]
  - Carlos Núñez: Os Amores Libres / Brotherhood of Stars [m]
  - Mário Pacheco: Fado Instrumental [m]
  - Gaiteiros de Lisboa: Invasões Bárbaras [m]
  - Madredeus: Instrumental / Os Dias da Madredeus [b] (vocal)
  - Amália Rodrigues: Estranha Forma de Vida (versão instrumental) [b] (vocal)
- Buscas YouTube: Carlos Paredes guitarra portuguesa | fado instrumental guitarra portuguesa | Carlos Nuñez gaita | gaita galega instrumental | música tradicional portuguesa instrumental
- Riscos: O fado é essencialmente cantado: restringir a guitarra solo/duo. Bom para portos e cultura marítima (cruza com t-mar). Importante para o usuário (lusófono).
- Já coberto: não

#### t-gb: Inglaterra, Gales e Bretanha (novo, prioridade média)

- Região: Inglaterra, Gales, Bretanha, Cornualha | Categoria: tc-eu | hue 160 | Subtítulo: Morris dance, harpa galesa e bombarde bretã
- Gêneros: folk inglês instrumental (morris, country dance), harpa galesa (telyn), música bretã (bombarde e biniou), música de Cornualha, Renaissance English (Dowland, virginalistas)
- Instrumentos: concertina, fiddle, pipe and tabor, harpa galesa, bombarde, biniou kozh, hurdy-gurdy, órgão de rua
- Obras/artistas emblemáticos:
  - Gustav Holst: St Paul's Suite / Brook Green Suite [m]
  - Ralph Vaughan Williams: English Folk Song Suite [a]
  - Alan Stivell: Tri Martolod (versão instrumental) [a]
  - Catrin Finch: Harpa galesa solo (álbuns) [m]
  - Tradicional (Inglaterra): Sellenger's Round / Sumer Is Icumen In [m]
  - Tradicional (Bretanha): bagad e bombarde (Bagad Kemper) [m]
- Buscas YouTube: Welsh harp instrumental traditional | Breton bombarde biniou instrumental | English folk morris dance tune instrumental | Cornish traditional instrumental | Alan Stivell harp instrumental
- Riscos: Boa lacuna para fantasia 'Camelot/Round Table'. Folk inglês é muitas vezes cantado; selecionar tunes. Sobreposição leve com t-ir, t-med e t-cla.
- Já coberto: parcial (Irlanda e Escócia em t-ir; Renascença em t-med)

### Rodada 3

#### t-afc: África Central e floresta equatorial (novo, prioridade baixa)

- Região: Congo, Camarões, Gabão, RDC | Categoria: tc-af | hue 70 | Subtítulo: Polifonia pigmeia, sanza e rumba instrumental
- Gêneros: polifonia Aka/Baka (principalmente vocal), sanza/likembe, rumba congolesa instrumental, percussão da floresta
- Instrumentos: sanza/likembe, tambores de fenda, xilofone de Camarões, violão soukous, trompas de chifre (Banda-Linda)
- Obras/artistas emblemáticos:
  - Konono Nº1: Congotronics (likembe amplificada) [m] (amplificado/lo-fi)
  - Franco e T.P.O.K. Jazz: rumba instrumental (seção sem canto) [b]
- Buscas YouTube: likembe sanza instrumental | Congo rumba guitar instrumental | Central African forest ambience music
- Riscos: Acervo fraco para instrumental puro: quase tudo vocal ou eletrônico. Mantida na rodada 3 como lacuna; pode ser fundida em t-ao se rendeu pouco.
- Já coberto: não

#### t-ph: Filipinas e arquipélago Malaio (novo, prioridade baixa)

- Região: Filipinas, Malásia, Brunei | Categoria: tc-as | hue 315 | Subtítulo: Kulintang, kubing e rondalla
- Gêneros: kulintang (Maranao, Maguindanao), kubing (bambu), rondalla (cordas), música das Cordilheiras (gangsa), joget/keroncong instrumental
- Instrumentos: kulintang, agung, dabakan, kubing, gangsa, bandurria, laúd, bangsi (flauta)
- Obras/artistas emblemáticos:
  - Danongan Kalanduyan: Kulintang Maguindanao (gravações) [m]
  - Tradicional (Filipinas): Cordillera gangsa ensemble [m]
  - Tradicional (Filipinas): Pandanggo sa Ilaw (rondalla instrumental) [m]
  - Tradicional (Filipinas): Kubing (bamboo jew's harp) [m]
  - Tradicional (Malásia): Joget instrumental / Kuda Kepang [b]
- Buscas YouTube: kulintang ensemble Maguindanao | Cordillera gangsa traditional | rondalla Philippines instrumental | kubing bamboo music | Philippine traditional instrumental
- Riscos: Acervo pequeno. Prioridade baixa: avaliar na rodada 3 se vale grupo próprio ou fundir em t-id/t-th.
- Já coberto: não

#### t-ok: Okinawa e Ryukyu (novo, prioridade baixa)

- Região: Okinawa, ilhas Ryukyu | Categoria: tc-as | hue 355 | Subtítulo: Sanshin e reino de Ryukyu
- Gêneros: sanshin instrumental, ryukyu koten (corte), eisa, shima uta instrumental
- Instrumentos: sanshin, sanba, kutu, fue, taiko de Okinawa
- Obras/artistas emblemáticos:
  - Rinken Band: Rinken Band (instrumentais) [b] (vocal)
  - Tradicional (Okinawa): Kudemaka / Hanafu (sanshin) [m]
  - Tradicional (Okinawa): Eisa drums [m]
  - Kina Shōkichi: Haisai Oji (sanshin) [b] (vocal)
- Buscas YouTube: sanshin instrumental Okinawa | Ryukyu traditional instrumental | Okinawan eisa drums
- Riscos: Muito vocal; baixo volume instrumental. Candidato a fusão com t-jt se render pouco.
- Já coberto: não

#### t-ht: Haiti e Caribe francófono/afro (novo, prioridade baixa)

- Região: Haiti, Martinica, Guadalupe, Porto Rico (bomba) | Categoria: tc-la | hue 350 | Subtítulo: Tambores de rara, vodou e ritmos da diáspora
- Gêneros: rara (processional), tambores rituais (sem canto), compas instrumental, biguine, bomba e plena instrumental
- Instrumentos: tambores (manman, segon, boula), vaksin (trompa de bambu), tchatcha, cuatro, barriles de bomba, clarineta de biguine
- Obras/artistas emblemáticos:
  - Tradicional (Haiti): Rara processional (instrumental) [b]
  - Ensemble Lakou Mizik: tambores rituais [b] (vocal)
  - Cuatro puertorriqueño: Danza e aguinaldo instrumental [b]
- Buscas YouTube: rara Haiti bamboo trumpet vaksin | Puerto Rico bomba instrumental | biguine Martinique instrumental
- Riscos: Tema religioso (vodou) delicado e acervo escasso; manter só em rodada 3 e possivelmente descartar ou fundir em t-cu/t-ja.
- Já coberto: não

#### t-ar: Oriente Médio (reforco, prioridade média)

- Região: Mundo árabe (Levante, Golfo, Iraque) | Categoria: tc-fr | hue 30 | Subtítulo: Oud, qanun e ney
- Gêneros: taqsim, música árabe clássica de câmara, dabke instrumental, música de beduínos (rababa), jazz oriental (oud), trilhas de fantasia árabe (Mil e Uma Noites)
- Instrumentos: oud, qanun, ney, rababa, buzuq, violino árabe, riq e darbuka, mijwiz
- Obras/artistas emblemáticos:
  - Munir Bashir: Iraqi Maqam: Taqsim (oud) [m]
  - Rabih Abou-Khalil: Blue Camel / Between Dusk and Dawn [m]
  - Simon Shaheen: Saltanah / Taqasim [m]
  - Mohammed Abdel Wahab: instrumentais clássicos (orquestra) [b]
- Buscas YouTube: taqsim oud instrumental | Munir Bashir oud | Rabih Abou-Khalil | qanun solo instrumental | Arabic classical instrumental orchestra
- Riscos: Hoje 5 faixas (Marcel Khalifé e Naseer Shamma). Reforçar com Munir Bashir, Rabih Abou-Khalil e conjuntos; manter distinção para t-mg/t-tr/t-pe/t-eg. Reavaliar nomes das novas categorias para não colidir.
- Já coberto: parcial (5 faixas)

#### t-bl: Finlândia, Báltico e Sámi (novo, prioridade baixa)

- Região: Finlândia, Estônia, Letônia, Lituânia, Sápmi | Categoria: tc-eu | hue 155 | Subtítulo: Kantele, kokle e paisagens do norte
- Gêneros: kantele (Kalevala), kokle/kankles, polka finlandesa, música das ilhas bálticas, joik (vocal, a evitar), Arvo Pärt (tintinnabuli)
- Instrumentos: kantele, kokle, kankles, jouhikko, nyckelharpa, flauta de osso, tambor sámi
- Obras/artistas emblemáticos:
  - Arvo Pärt: Spiegel im Spiegel [a]
  - Arvo Pärt: Fratres [a]
  - Värttinä: instrumentais [b] (vocal)
  - Tradicional (Finlândia): kantele solo (Kalevala) [m]
  - Tradicional (Letônia): kokle ensemble [b]
  - Wimme Saari: joik (vocal) [b] (vocal)
- Buscas YouTube: kantele instrumental Finnish | Kalevala music instrumental | kokle Latvian instrumental | Baltic folk instrumental | Arvo Pärt Spiegel im Spiegel
- Riscos: Boa parte já coberta por t-nr (Sibelius, nyckelharpa). Jouhikko e kantele são o diferencial; Pärt pode ir para t-sac/t-pia. Prioridade baixa.
- Já coberto: parcial (t-nr)

#### t-pl: Polônia e Boêmia (novo, prioridade baixa)

- Região: Polônia, República Tcheca, Eslováquia | Categoria: tc-eu | hue 135 | Subtítulo: Mazurca, polonaise, dumka e danças eslavas
- Gêneros: mazurca/polonaise, polca boêmia, danças eslavas, música de câmara tcheca, gaita de górale (Tatras)
- Instrumentos: piano, violino, gaita (dudy), cimbalom, fiddle górale, orquestra
- Obras/artistas emblemáticos:
  - Frédéric Chopin: Polonaise 'Heróica' / Mazurcas [a]
  - Antonín Dvořák: Danças Eslavas Op. 46 e 72 [a]
  - Bedřich Smetana: O Moldava (Má Vlast) [a]
  - Leoš Janáček: Sinfonietta [a]
  - Tradicional (Podhale): Muzyka Górali [m]
  - Wojciech Kilar: Dracula / O Pianista (trilhas) [m]
- Buscas YouTube: Chopin mazurka | Dvořák Slavonic Dances | Smetana Vltava | Polish górale music instrumental | Czech folk instrumental
- Riscos: Quase tudo já pode estar em t-cla/t-ru; a justificativa do grupo é regional, não nova. Possível apenas como tag em t-ru. Prioridade baixa; decidir na revisão.
- Já coberto: parcial (clássico em t-cla e t-ru)

#### t-es: Espanha (reforco, prioridade média)

- Região: Espanha (Andaluzia, Galícia, Castela, País Basco) | Categoria: tc-fr | hue 5 | Subtítulo: Violão flamenco e guitarra clássica
- Gêneros: flamenco instrumental (toque), guitarra clássica espanhola, fandango/jota, música sefardita e moura (Al-Andalus), gaita galega (ver t-pt), txalaparta basca
- Instrumentos: violão flamenco, violão clássico, castanholas, palmas, cajón, bandurria, laúd
- Obras/artistas emblemáticos:
  - Vicente Amigo: Tierra / Ciudad de las Ideas [m]
  - Sabicas: Flamenco Fury / Rasgueado [m]
  - Joaquín Rodrigo: Concierto de Aranjuez (Adagio) [a]
  - Isaac Albéniz: Granada / Sevilla [a]
  - Enrique Granados: Danza Española nº 5 'Andaluza' [a]
  - Manuel de Falla: Danza Ritual del Fuego [a]
  - Paco de Lucía: Mi Niño Curro / Zyryab [m]
- Buscas YouTube: flamenco guitar instrumental | Vicente Amigo | Concierto de Aranjuez Adagio | Granados Danza Española | Manuel de Falla fire dance
- Riscos: Já tem 5 faixas (Paco de Lucía, Tárrega, Albéniz, Sarasate, Ravel). Reforçar com Rodrigo, Granados e Falla; diferença para t-pt e t-fa (Morricone).
- Já coberto: parcial (5 faixas)

#### t-cig: Cigano e Balcãs (reforco, prioridade média)

- Região: Hungria, Romênia, Sérvia, Bulgária, Macedônia | Categoria: tc-fr | hue 350 | Subtítulo: Violino, cimbalom e clarinete
- Gêneros: verbunkos/csárdás, doina romena, brass band dos Balcãs, música de casamento búlgaro, flauta de pã romena, kolo sérvio
- Instrumentos: violino, cimbalom, clarinete, acordeão, nai (flauta de pã), trompetes sérvios, tarambuka
- Obras/artistas emblemáticos:
  - Gheorghe Zamfir: Doina de Jale / The Lonely Shepherd (nai) [a]
  - Ivo Papasov: Orpheus Ascending (1989) [a]
  - Goran Bregović: Kalašnjikov (Underground) [a]
  - Taraf de Haïdouks: Dumbala Dumba / Instrumentais [m] (parte vocal)
  - Boban Marković Orkestar: Goran Bregović / Brass band (instrumental) [m]
  - Béla Bartók: Danças Populares Romenas [a]
  - Franz Liszt: Rapsódia Húngara nº 2 [a]
- Buscas YouTube: Gheorghe Zamfir nai instrumental | Ivo Papasov wedding band | Balkan brass band instrumental | Romanian lautari instrumental | cimbalom Hungarian instrumental
- Riscos: O grupo atual repete 'Csárdás' 3 vezes: diversificar. Algumas faixas são rápidas e festivas (casamento) — úteis para taverna agitada.
- Já coberto: parcial (5 faixas; 3 são 'Csárdás')

#### t-gr: Grécia e Mediterrâneo (reforco, prioridade baixa)

- Região: Grécia, Chipre, Mediterrâneo oriental | Categoria: tc-fr | hue 195 | Subtítulo: Bouzouki e sirtaki
- Gêneros: rebetiko instrumental, laïkó, kalamatianos/dança de ilha, música bizantina instrumental, Creta (lyra, laouto)
- Instrumentos: bouzouki, baglamas, lyra cretense, laouto, santouri, clarineta grega, tzouras
- Obras/artistas emblemáticos:
  - Vangelis: Chariots of Fire / Conquest of Paradise (sinte) [m] (ex.: Mythodea)
  - Psarantonis: Lyra cretense (instrumental) [m]
  - Nikos Skalkottas: 36 Greek Dances [a]
  - Manos Hadjidakis: Never on Sunday (instrumental) [m]
  - Markos Vamvakaris: rebetiko instrumental [b]
- Buscas YouTube: Greek bouzouki instrumental | Cretan lyra instrumental | rebetiko instrumental | Skalkottas Greek Dances
- Riscos: Para fantasia grega/mitologia (Olimpo, Troia) falta o antigo: música da Grécia antiga é reconstrução (Petros Tabouris, Atrium Musicae). Marcar como 'reconstrução'.
- Já coberto: parcial (5 faixas)

#### t-ca: Ásia Central e Mongólia (reforco, prioridade baixa)

- Região: Mongólia, Tuva, Cazaquistão, Uzbequistão, Uigur | Categoria: tc-fr | hue 35 | Subtítulo: Estepes e cavalaria
- Gêneros: morin khuur, dombra, rubab/dutar uigur, muqam (Rota da Seda), urtiin duu (instrumental), música da Rota da Seda
- Instrumentos: morin khuur, dombra, rubab, dutar, doira, tovshuur, kobyz, igil
- Obras/artistas emblemáticos:
  - Kitarō: Silk Road [a]
  - Yo-Yo Ma e Silk Road Ensemble: Silk Road Journeys (2001) [a]
  - Abdulla Mijit: Muqam / dutar [m]
- Buscas YouTube: Silk Road ensemble instrumental | Uyghur dutar rubab instrumental | Uzbek dutar instrumental | Kazakh kobyz instrumental
- Riscos: O grupo atual (15 faixas) já está forte; incluir 'Rota da Seda' com Uzbequistão/Uigur como complemento. Evitar The HU/rock folk (já presente).
- Já coberto: sim (15 faixas)

#### t-cv: Cabo Verde e lusofonia africana (novo, prioridade baixa)

- Região: Cabo Verde, Angola, Moçambique (lusófona) | Categoria: tc-af | hue 25 | Subtítulo: Morna instrumental, cavaquinho e violão
- Gêneros: morna instrumental, coladeira, funaná (acordeão), semba instrumental, marrabenta (guitarra)
- Instrumentos: cavaquinho, violão, clarinete, acordeão (gaita), ferrinho, kissange, marimba
- Obras/artistas emblemáticos:
  - Bau: Violão cabo-verdiano (álbuns) [m]
  - Mário Lúcio: Instrumentais [b]
  - Waldemar Bastos: semba instrumental (versões) [b]
  - Tchiss Mendes: funaná instrumental [b]
- Buscas YouTube: morna instrumental violão Cabo Verde | funaná acordeão instrumental | semba instrumental Angola | marrabenta instrumental
- Riscos: Acervo fraco para instrumental; candidato a fusão em t-ao ou descarte na revisão.
- Já coberto: não

## 6. Culturas avaliadas e fundidas/descartadas

- Somália/Sudão/Sahel (música tuaregue): fundida em t-mg
- Madagascar: fundida em t-al
- Taiti/Samoa/Fiji/Tonga/Aotearoa: fundida em t-po
- Uigur/Uzbeque/Kazakh (Rota da Seda): reforço de t-ca
- Laos/Camboja/Mianmar: fundida em t-th
- Paraguai e Uruguai: fundida em t-ag
- Venezuela: fundida em t-co
- Inuit/Ártico: descartada (quase só canto de garganta, vocal)
- Sámi (joik): descartada (vocal); fica em t-bl só como contexto
- Gospel instrumental: fundida em t-usb (acervo pequeno)
- Western/Faroeste: já existe em t-fa; t-usa/t-usb cruzam por tm
- Estados Unidos: folk dos Apalaches: em t-usa
- Tango/Piazzolla: parte já em t-mx; foco novo em t-ag
