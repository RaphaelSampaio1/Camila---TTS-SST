
# 🤖 Chatbot Offline com TTS e STT

Um chatbot totalmente offline que permite interação por texto e voz, utilizando modelos locais de IA.

## 📋 Características

- ✅ **100% Offline** - Funciona sem internet após configuração inicial
- 🎤 **Entrada de Voz** - Reconhecimento de fala usando Whisper
- 🔊 **Saída de Voz** - Síntese de voz usando pyttsx3
- 💬 **Chat Inteligente** - IA conversacional local usando Ollama
- 🖥️ **Interface Gráfica** - GUI amigável com Tkinter
- 📦 **Portável** - Pode ser convertido em EXE standalone

## 🛠️ Tecnologias Utilizadas

| Componente | Tecnologia |
|------------|------------|
| **LLM Local** | Ollama (llama2, mixtral, etc.) |
| **Speech-to-Text** | Faster-Whisper |
| **Text-to-Speech** | pyttsx3 |
| **Interface** | Tkinter |
| **Empacotamento** | PyInstaller |

## 📁 Estrutura do Projeto

```
tts_stt_project/
│
├── main.py                 # Aplicação principal
├── config.py              # Configurações do sistema
├── requirements.txt       # Dependências Python
├── build_exe.bat         # Script para criar EXE
│
└── modules/
    ├── __init__.py
    ├── local_llm.py       # Integração com Ollama
    ├── speech_to_text.py  # Reconhecimento de voz
    ├── text_to_speech.py  # Síntese de voz
    └── gui.py             # Interface gráfica
```

## 🚀 Instalação e Configuração

### Pré-requisitos

- **Python 3.8 ou superior**
- **Windows 10/11** (para criar EXE)
- **8GB RAM** (mínimo recomendado)
- **5GB espaço em disco** (para modelos)

### Passo 1: Instalar Python

1. Baixe Python em: https://www.python.org/downloads/
2. Durante instalação, **marque "Add Python to PATH"**
3. Verifique instalação:
   ```bash
   python --version
   ```

### Passo 2: Instalar Ollama

O Ollama é essencial para o funcionamento do chatbot.

1. **Baixar Ollama:**
   - Acesse: https://ollama.com/
   - Baixe a versão para Windows
   - Execute o instalador

2. **Verificar instalação:**
   ```bash
   ollama --version
   ```

3. **Baixar modelo de IA:**
   ```bash
   ollama pull llama2
   ```
   
   **Outros modelos disponíveis:**
   - `ollama pull mistral` - Modelo rápido e eficiente
   - `ollama pull mixtral` - Modelo mais avançado
   - `ollama pull codellama` - Especializado em código

4. **Testar Ollama:**
   ```bash
   ollama run llama2
   ```
   Digite uma mensagem para testar. Use `/bye` para sair.

### Passo 3: Configurar o Projeto

1. **Abrir terminal na pasta do projeto:**
   ```bash
   cd C:\caminho\para\tts_stt_project
   ```

2. **Criar ambiente virtual (recomendado):**
   ```bash
   python -m venv venv
   ```

3. **Ativar ambiente virtual:**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Instalar dependências:**
   ```bash
   pip install -r requirements.txt
   ```

   **Nota:** A primeira vez que executar, o Whisper irá baixar o modelo automaticamente (pode demorar alguns minutos).

### Passo 4: Configurar VSCode (Opcional)

1. **Instalar VSCode:**
   - Download: https://code.visualstudio.com/

2. **Instalar extensão Python:**
   - Abra VSCode
   - Vá em Extensions (Ctrl+Shift+X)
   - Procure "Python" e instale

3. **Abrir projeto:**
   - File → Open Folder
   - Selecione a pasta `tts_stt_project`

4. **Selecionar interpretador Python:**
   - Ctrl+Shift+P
   - Digite "Python: Select Interpreter"
   - Escolha o ambiente virtual (venv)

## ▶️ Como Executar

### Método 1: Linha de Comando

```bash
python main.py
```

### Método 2: VSCode

1. Abra `main.py` no VSCode
2. Pressione `F5` ou clique em "Run" → "Start Debugging"

### Método 3: Duplo Clique (Windows)

Crie um arquivo `run.bat`:
```batch
@echo off
call venv\Scripts\activate
python main.py
pause
```

## 🎮 Como Usar o Chatbot

### Interface do Chatbot

1. **Área de Conversa** - Mostra o histórico de mensagens
2. **Campo de Texto** - Digite suas mensagens aqui
3. **Botão "Enviar"** - Envia mensagem de texto (ou pressione Enter)
4. **Botão "🎤 Falar"** - Inicia gravação de voz
5. **Botão "⏹️ Parar"** - Interrompe processamento
6. **Botão "🗑️ Limpar Conversa"** - Limpa histórico

### Usando Entrada de Texto

1. Digite sua mensagem no campo de texto
2. Pressione Enter ou clique em "Enviar"
3. Aguarde a resposta do bot
4. O bot falará a resposta automaticamente

### Usando Entrada de Voz

1. Clique no botão "🎤 Falar"
2. Comece a falar quando ver "🎤 Ouvindo..."
3. O sistema detecta automaticamente quando você para de falar
4. Sua fala será transcrita e enviada ao bot
5. O bot responderá por texto e voz

## ⚙️ Personalização

### Alterar Configurações

Edite o arquivo `config.py`:

```python
# Mudar modelo de IA
OLLAMA_CONFIG = {
    "model": "mistral",  # Altere aqui
    "temperature": 0.7,   # Criatividade (0.0-1.0)
}

# Mudar modelo Whisper (tamanho vs precisão)
WHISPER_CONFIG = {
    "model_size": "base",  # tiny, base, small, medium, large
    "language": "pt",      # Idioma
}

# Ajustar velocidade da fala
TTS_CONFIG = {
    "rate": 150,    # Palavras por minuto
    "volume": 0.9,  # Volume (0.0-1.0)
}
```

### Modelos Whisper Disponíveis

| Modelo | Tamanho | RAM | Velocidade | Precisão |
|--------|---------|-----|------------|----------|
| tiny | ~75 MB | 1 GB | Muito Rápido | Básica |
| base | ~150 MB | 1 GB | Rápido | Boa |
| small | ~500 MB | 2 GB | Médio | Muito Boa |
| medium | ~1.5 GB | 5 GB | Lento | Excelente |
| large | ~3 GB | 10 GB | Muito Lento | Máxima |

**Recomendação:** Use `base` para melhor equilíbrio.

## 📦 Criar Arquivo EXE

### Método 1: Usar Script Automático

```bash
build_exe.bat
```

### Método 2: Manual com PyInstaller

1. **Instalar PyInstaller:**
   ```bash
   pip install pyinstaller
   ```

2. **Criar EXE básico:**
   ```bash
   pyinstaller --onefile --windowed --name="ChatbotOffline" main.py
   ```

3. **Criar EXE completo com ícone:**
   ```bash
   pyinstaller --onefile --windowed --icon=icon.ico --name="ChatbotOffline" --add-data "config.py;." --add-data "modules;modules" main.py
   ```

4. **Localizar EXE:**
   - O arquivo estará em `dist/ChatbotOffline.exe`

### Opções do PyInstaller

| Opção | Descrição |
|-------|-----------|
| `--onefile` | Cria um único arquivo EXE |
| `--windowed` | Remove console (apenas GUI) |
| `--console` | Mantém console para debug |
| `--icon=icon.ico` | Define ícone do EXE |
| `--name="Nome"` | Nome do executável |
| `--add-data` | Inclui arquivos adicionais |

### ⚠️ Importante para Distribuição

O EXE criado **NÃO inclui o Ollama**. Para distribuir:

1. **Opção 1 - Usuário instala Ollama:**
   - Forneça instruções para instalar Ollama
   - Usuário deve baixar modelo: `ollama pull llama2`

2. **Opção 2 - Instalar tudo junto:**
   - Crie instalador que inclui:
     - Seu EXE
     - Ollama installer
     - Script de configuração automática

3. **Opção 3 - Distribuir pasta completa:**
   - Distribua pasta com:
     - EXE
     - Instruções de instalação
     - Links para downloads necessários

## 🐛 Solução de Problemas

### Problema: "Ollama não está rodando"

**Solução:**
1. Verifique se Ollama está instalado: `ollama --version`
2. Inicie Ollama: Abra terminal e execute `ollama serve`
3. Ou simplesmente rode: `ollama run llama2`

### Problema: "Modelo Whisper não carregado"

**Solução:**
1. Verifique conexão com internet na primeira execução
2. Aguarde download do modelo (pode demorar)
3. Se falhar, delete cache: `C:\Users\SeuUsuario\.cache\whisper`

### Problema: "Nenhuma voz TTS disponível"

**Solução:**
1. Windows: Instale vozes em português
2. Configurações → Hora e Idioma → Fala
3. Baixe "Portuguese (Brazil)" voice pack

### Problema: "Microfone não funciona"

**Solução:**
1. Verifique permissões do microfone
2. Windows: Configurações → Privacidade → Microfone
3. Teste microfone em outras aplicações
4. Selecione microfone correto no sistema

### Problema: EXE não abre

**Solução:**
1. Execute no console para ver erros: `ChatbotOffline.exe` via CMD
2. Verifique se todas dependências foram incluídas
3. Recompile com `--console` para debug

### Problema: "Permission Denied" ao instalar dependências

**Solução:**
1. Execute terminal como Administrador
2. Ou use: `pip install --user -r requirements.txt`

## 📊 Requisitos de Sistema

### Mínimo
- CPU: Dual-core 2.0 GHz
- RAM: 4 GB
- Disco: 5 GB livres
- SO: Windows 10

### Recomendado
- CPU: Quad-core 2.5 GHz ou superior
- RAM: 8 GB ou mais
- Disco: 10 GB livres (SSD recomendado)
- SO: Windows 11
- GPU: NVIDIA (opcional, para acelerar Whisper)

## 🔧 Desenvolvimento

### Testar Módulos Individualmente

```bash
# Testar LLM
python modules/local_llm.py

# Testar TTS
python modules/text_to_speech.py

# Testar STT
python modules/speech_to_text.py

# Testar GUI
python modules/gui.py
```

### Adicionar Novos Modelos

Para usar outros modelos do Ollama:

1. **Baixar modelo:**
   ```bash
   ollama pull nome_do_modelo
   ```

2. **Alterar config.py:**
   ```python
   OLLAMA_CONFIG = {
       "model": "nome_do_modelo"
   }
   ```

### Usar GPU para Whisper

Se tiver GPU NVIDIA:

1. **Instalar CUDA Toolkit**
2. **Alterar config.py:**
   ```python
   WHISPER_CONFIG = {
       "device": "cuda",
       "compute_type": "float16"
   }
   ```

## 📚 Recursos Adicionais

- **Ollama:** https://ollama.com/
- **Whisper:** https://github.com/openai/whisper
- **PyInstaller:** https://pyinstaller.org/
- **Tkinter:** https://docs.python.org/3/library/tkinter.html

## 🤝 Contribuindo

Para melhorias:
1. Modifique os arquivos necessários
2. Teste todas funcionalidades
3. Documente mudanças

## 📄 Licença

Este projeto é de código aberto para uso pessoal e educacional.

## 🆘 Suporte

Para dúvidas ou problemas:
1. Verifique seção "Solução de Problemas"
2. Revise logs de erro no console
3. Teste módulos individualmente

---

**Desenvolvido com ❤️ usando Python**

*Última atualização: 2025*
