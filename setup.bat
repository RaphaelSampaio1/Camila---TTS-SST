
@echo off
title Setup - Chatbot Offline

echo ========================================
echo   SETUP - CHATBOT OFFLINE
echo ========================================
echo.

echo Este script ira configurar o ambiente.
echo.
pause

echo.
echo [1/4] Criando ambiente virtual...
python -m venv venv
if errorlevel 1 (
    echo ERRO: Falha ao criar ambiente virtual
    pause
    exit /b 1
)
echo OK!

echo.
echo [2/4] Ativando ambiente virtual...
call venv\Scripts\activate.bat
echo OK!

echo.
echo [3/4] Instalando dependencias...
echo (Isso pode demorar alguns minutos...)
pip install -r requirements.txt
if errorlevel 1 (
    echo ERRO: Falha ao instalar dependencias
    pause
    exit /b 1
)
echo OK!

echo.
echo [4/4] Verificando Ollama...
ollama --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo AVISO: Ollama nao encontrado!
    echo.
    echo Por favor, instale Ollama:
    echo 1. Acesse: https://ollama.com/
    echo 2. Baixe e instale
    echo 3. Execute: ollama pull llama2
    echo.
) else (
    echo OK! Ollama instalado.
    echo.
    echo Deseja baixar o modelo llama2 agora? (S/N)
    set /p download="Resposta: "
    if /i "%download%"=="S" (
        echo.
        echo Baixando modelo llama2...
        echo (Isso vai demorar - modelo tem varios GB)
        ollama pull llama2
    )
)

echo.
echo ========================================
echo   SETUP CONCLUIDO!
echo ========================================
echo.
echo Proximo passo: Execute run.bat
echo.
pause
