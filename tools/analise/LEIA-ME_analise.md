# Conferir as faixas novas no seu computador

O que faz: baixa os primeiros 2 minutos de cada faixa nova (só para análise, em pasta temporária que é apagada), mede **título/canal/duração reais do vídeo**, **probabilidade de voz** (PANNs), ritmo, energia e dinâmica, e gera:

- `ver_r4_C.json` — vereditos (`remover`, `ajustar`, `ok`) que o catálogo aplica sozinho (`tools/aplica_revisao_r4.py`);
- `para_ouvir.md` — os casos em que a medida não basta e vale escutar.

**Honestidade:** o programa mede, não escuta música. "ok" significa "as medidas não contradizem o catálogo". Voz/canto é indício estatístico; combate × calma por medida é aproximado.

## Como usar (Windows)
1. Tenha Python (python.org, marque "Add to PATH") e ffmpeg (`winget install Gyan.FFmpeg`).
2. Coloque nesta pasta: `analisar_obras.py`, `gera_veredito.py`, `analisar_faixas_novas.bat`, `prioridade_novas.txt`.
3. Dê dois cliques em `analisar_faixas_novas.bat`. Ele instala as bibliotecas, baixa o `musicas.json` atual do site, analisa e gera os vereditos.
4. Pode interromper e abrir de novo: continua de onde parou. Se o YouTube limitar, o programa espera sozinho (não tenta burlar).
5. Me envie `ver_r4_C.json` e `para_ouvir.md` (e, se quiser, `analise_acustica\compacto\lote_*.json`).

## Regras dos vereditos
- **remover:** não baixou/indisponível; voz forte (PANNs ≥ 0,70 em ≥ 40% dos trechos); vídeo com mais de 20 min (álbum) ou menos de 25 s.
- **ajustar:** voz moderada (0,40–0,70) → `voc=1`; faixa de combate com medidas bem calmas → tranquila.
- **para ouvir:** título do YouTube pouco parecido com o do catálogo; voz entre 0,25 e 0,40.

`prioridade_novas.txt` lista só as faixas adicionadas por último. Para analisar todas as ~875 "não conferidas", apague esse arquivo (leva várias horas por causa do limite do YouTube).
