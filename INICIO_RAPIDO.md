# 🚀 Início Rápido - Chatbot TTS/STT Offline

## ⚡ 3 Passos para Começar

### 1️⃣ Instale o Ollama e Baixe um Modelo

```bash
# Baixe e instale o Ollama de: https://ollama.com/

# Depois, baixe um modelo (escolha um):
ollama pull llama2          # Recomendado - 4GB
ollama pull tinyllama       # Mais rápido - 1.4GB
ollama pull mistral         # Mais avançado - 4GB
```

⏱️ **Aguarde:** O download pode levar alguns minutos dependendo da sua conexão.

### 2️⃣ Instale as Dependências Python

```bash
pip install -r requirements.txt
```

### 3️⃣ Execute a Aplicação

```bash
python main.py
```

---

## ✅ Verificação Rápida

**Se algo não funcionar**, execute o diagnóstico:

```bash
python diagnose_ollama.py
```

Este script verificará:
- ✅ Ollama está rodando?
- ✅ Modelo instalado?
- ✅ Configuração correta?

---

## 🎮 Como Usar

### Interface Gráfica

1. **Digite uma mensagem** na caixa de texto e pressione Enter
2. **Clique em "🎤 Falar"** para usar voz
   - Fale sua pergunta
   - O bot responderá por voz e texto

### Botões

- **🎤 Falar**: Ativa o microfone para entrada de voz
- **⏹️ Parar**: Interrompe a gravação/fala
- **🗑️ Limpar**: Limpa o histórico de chat

---

## ⚙️ Configuração Básica

Edite `config.py` para personalizar:

```python
# Mudar o modelo
OLLAMA_CONFIG = {
    "model": "llama2",  # Mude para "mistral", "tinyllama", etc.
}

# Ajustar velocidade da voz
TTS_CONFIG = {
    "rate": 150,  # Aumente para fala mais rápida
}

# Idioma do reconhecimento de voz
WHISPER_CONFIG = {
    "language": "pt",  # Português
}
```

---

## 🔧 Solução Rápida de Problemas

### ❌ "Ollama não está rodando"
**Solução:** Abra o aplicativo Ollama ou execute `ollama serve` no terminal

### ❌ "Modelo não encontrado" ou Erro 404
**Solução:** Execute `ollama pull llama2`

### ❌ "Whisper não carregou"
**Solução:** Aguarde - O modelo é baixado automaticamente na primeira execução

### ❌ Bot responde muito devagar
**Solução:** Use um modelo menor
```bash
ollama pull tinyllama
```
Depois edite `config.py` e mude para `"model": "tinyllama"`

---

## 📚 Documentação Completa

- **GUIA_RESOLUCAO_PROBLEMAS.md** - Solução detalhada de todos os problemas
- **README.md** - Documentação completa do projeto
- **diagnose_ollama.py** - Script de diagnóstico automático

---

## 🎯 Comandos Úteis

```bash
# Listar modelos instalados
ollama list

# Testar modelo manualmente
ollama run llama2

# Remover modelo
ollama rm llama2

# Verificar tudo está ok
python test_modules.py

# Diagnóstico do Ollama
python diagnose_ollama.py
```

---

## 💡 Dicas

- **Primeira execução:** Pode demorar alguns minutos para baixar o modelo Whisper
- **Microfone:** Certifique-se que seu microfone está conectado e funcionando
- **RAM:** Recomendado ter pelo menos 8GB de RAM
- **Modelos:** Quanto maior o modelo, melhor a qualidade, mas mais lento

---

## 📞 Precisa de Ajuda?

1. Execute `python diagnose_ollama.py`
2. Execute `python test_modules.py`
3. Leia `GUIA_RESOLUCAO_PROBLEMAS.md`
4. Verifique se o Ollama está rodando (ícone na bandeja do sistema)

---

**🎉 Pronto! Agora você tem um chatbot offline completo funcionando!**
