
# 🚀 Guia Rápido - Chatbot Offline

## ⚡ Início Rápido (5 minutos)

### 1️⃣ Instalar Ollama
```bash
# Baixe e instale: https://ollama.com/
# Após instalação, baixe o modelo:
ollama pull llama2
```

### 2️⃣ Instalar Dependências Python
```bash
cd tts_stt_project
pip install -r requirements.txt
```

### 3️⃣ Executar
```bash
python main.py
```

## 🎯 Uso Básico

### Por Texto:
1. Digite sua mensagem
2. Pressione Enter
3. Bot responde por texto e voz

### Por Voz:
1. Clique em "🎤 Falar"
2. Fale sua mensagem
3. Aguarde silêncio ser detectado
4. Bot responde

## 🔧 Configuração Rápida

### Mudar Modelo de IA
Edite `config.py`:
```python
OLLAMA_CONFIG = {
    "model": "mistral"  # ou "mixtral", "codellama"
}
```

### Ajustar Velocidade da Fala
Edite `config.py`:
```python
TTS_CONFIG = {
    "rate": 180  # Mais rápido
}
```

## 📦 Criar EXE
```bash
build_exe.bat
```
EXE estará em: `dist/ChatbotOffline.exe`

## ❓ Problemas Comuns

### "Ollama não está rodando"
```bash
# Execute em outro terminal:
ollama serve
```

### "Microfone não funciona"
- Verifique permissões do Windows
- Configurações → Privacidade → Microfone

### "TTS sem voz em português"
- Baixe pacote de voz PT-BR no Windows
- Configurações → Hora e Idioma → Fala

## 📚 Mais Informações
Veja `README.md` para guia completo.
