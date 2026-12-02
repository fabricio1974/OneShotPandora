@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
echo ============================================================
echo  Music RPG - conferir as faixas novas (medir; nao e escuta)
echo ============================================================
where python >nul 2>nul || (echo Python nao encontrado. Instale em python.org e marque "Add to PATH". & pause & exit /b 1)
where ffmpeg >nul 2>nul || (echo ffmpeg nao encontrado. Instale com:  winget install Gyan.FFmpeg   ^(depois feche e abra este arquivo de novo^) & pause & exit /b 1)
echo.
echo [1/4] Instalando/atualizando bibliotecas (so demora na 1a vez)...
python -m pip install --upgrade numpy librosa yt-dlp soundfile pyloudnorm scikit-learn panns-inference
echo.
echo [2/4] Baixando o catalogo atual do site...
curl -L -s -o musicas.json "https://fabricio1974.github.io/OneShotPandora/musicrpg/catalogo/musicas.json"
if errorlevel 1 (echo Nao consegui baixar o catalogo. Veja a internet. & pause & exit /b 1)
echo.
echo [3/4] Analisando as faixas marcadas "nao conferida de ouvido".
echo       Pode demorar (o YouTube limita pedidos; o programa espera sozinho). Pode fechar e abrir de novo: ele continua de onde parou.
if exist prioridade_novas.txt (
  echo Usando a lista prioritaria ^(faixas adicionadas por ultimo^). Para analisar TODAS as nao conferidas, apague prioridade_novas.txt.
  python analisar_obras.py --lista prioridade_novas.txt --duracao 120
) else (
  python analisar_obras.py --revisar --duracao 120
)
echo.
echo [4/4] Gerando vereditos...
python gera_veredito.py
echo.
echo ============================================================
echo  PRONTO. Me envie estes arquivos desta pasta:
echo    - ver_r4_C.json
echo    - para_ouvir.md
echo    - analise_acustica\compacto\lote_*.json   (opcional)
echo ============================================================
explorer .
pause
