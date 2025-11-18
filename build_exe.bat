
@echo off
echo =========================================
echo  Construindo Chatbot Offline EXE
echo =========================================
echo.

REM Ativa ambiente virtual se existir
if exist venv\Scripts\activate.bat (
    echo Ativando ambiente virtual...
    call venv\Scripts\activate.bat
)

REM Verifica se PyInstaller está instalado
python -c "import PyInstaller" 2>nul
if errorlevel 1 (
    echo PyInstaller nao encontrado. Instalando...
    pip install pyinstaller
)

echo.
echo Criando executavel...
echo.

REM Cria o executável
pyinstaller --onefile ^
    --windowed ^
    --name="ChatbotOffline" ^
    --add-data "config.py;." ^
    --add-data "modules;modules" ^
    --hidden-import=pyttsx3.drivers ^
    --hidden-import=pyttsx3.drivers.sapi5 ^
    --collect-all faster_whisper ^
    --collect-all sounddevice ^
    main.py

echo.
if exist dist\ChatbotOffline.exe (
    echo =========================================
    echo  SUCESSO! EXE criado em: dist\ChatbotOffline.exe
    echo =========================================
    echo.
    echo IMPORTANTE:
    echo - O EXE precisa do Ollama instalado e rodando
    echo - Certifique-se de ter um modelo baixado: ollama pull llama2
    echo.
) else (
    echo =========================================
    echo  ERRO ao criar EXE
    echo =========================================
    echo Verifique os erros acima.
)

pause
