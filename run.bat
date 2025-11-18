
@echo off
title Chatbot Offline - TTS/STT

echo ========================================
echo   CHATBOT OFFLINE - TTS/STT
echo ========================================
echo.

REM Verifica se ambiente virtual existe
if exist venv\Scripts\activate.bat (
    echo Ativando ambiente virtual...
    call venv\Scripts\activate.bat
    echo.
)

REM Verifica se Ollama está rodando
echo Verificando Ollama...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo.
    echo [AVISO] Ollama nao parece estar rodando.
    echo.
    echo Para iniciar Ollama, abra outro terminal e execute:
    echo    ollama serve
    echo.
    echo Ou baixe/instale em: https://ollama.com/
    echo.
    pause
)

echo.
echo Iniciando chatbot...
echo.

python main.py

echo.
pause
