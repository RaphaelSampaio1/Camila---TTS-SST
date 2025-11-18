# 🔧 Guia de Resolução de Problemas - Chatbot TTS/STT

## ❌ Erro 404: "404 Client Error: Not Found for url: http://localhost:11434/api/generate"

Este é o erro mais comum e geralmente significa que **o modelo Ollama não está baixado** no seu sistema.

### 🎯 Solução Rápida

1. **Abra o PowerShell ou CMD como Administrador**

2. **Verifique se o Ollama está rodando:**
   ```bash
   ollama list
   ```

3. **Se a lista estiver vazia ou o modelo "llama2" não aparecer, baixe-o:**
   ```bash
   ollama pull llama2
   ```
   
   ⏱️ **Atenção:** O download pode levar alguns minutos (o modelo tem ~4GB)

4. **Verifique se o download foi concluído:**
   ```bash
   ollama list
   ```
   
   Você deve ver algo como:
   ```
   NAME            ID              SIZE    MODIFIED
   llama2:latest   78e26419b446    3.8 GB  2 hours ago
   ```

5. **Teste o modelo manualmente:**
   ```bash
   ollama run llama2
   ```
   
   Digite uma mensagem de teste. Se responder, está funcionando! 
   Digite `/bye` para sair.

6. **Execute a aplicação novamente**

---

## 🔍 Outros Problemas Comuns

### 1. "Ollama não está rodando"

**Sintoma:** A aplicação diz que não consegue conectar ao Ollama.

**Soluções:**

- **Windows:** Verifique se o ícone do Ollama está na bandeja do sistema (system tray)
  - Se não estiver, procure "Ollama" no menu Iniciar e abra
  - Ou execute no PowerShell: `ollama serve`

- **Verifique a porta:**
  ```bash
  netstat -ano | findstr :11434
  ```
  Deve mostrar que algo está escutando na porta 11434

### 2. Modelo Whisper não carrega

**Sintoma:** "Modelo Whisper não carregado. Entrada de voz não funcionará."

**Soluções:**

1. **Instale as dependências:**
   ```bash
   pip install faster-whisper sounddevice numpy
   ```

2. **Na primeira execução, o Whisper baixa o modelo automaticamente**
   - Aguarde alguns minutos
   - Requer conexão com internet

3. **Se persistir, tente reinstalar:**
   ```bash
   pip uninstall faster-whisper
   pip install faster-whisper --no-cache-dir
   ```

### 3. Erro de voz (TTS) não funciona

**Sintoma:** O bot não fala as respostas.

**Soluções:**

1. **Windows:** Verifique se você tem vozes instaladas
   - Abra: Configurações → Hora e Idioma → Fala
   - Baixe vozes em português se necessário

2. **Teste pyttsx3:**
   ```bash
   pip install pyttsx3
   ```
   
   Crie um arquivo `test_tts.py`:
   ```python
   import pyttsx3
   engine = pyttsx3.init()
   engine.say("Teste de voz")
   engine.runAndWait()
   ```

### 4. Resposta do bot é muito lenta

**Causas:** Modelo grande, CPU fraca, pouca RAM

**Soluções:**

1. **Use um modelo menor:**
   ```bash
   ollama pull tinyllama
   ```
   
   Depois edite `config.py`:
   ```python
   OLLAMA_CONFIG = {
       "model": "tinyllama",  # Modelo mais rápido e leve
       ...
   }
   ```

2. **Ajuste a temperatura para respostas mais diretas:**
   Em `config.py`:
   ```python
   OLLAMA_CONFIG = {
       "temperature": 0.3,  # Menos criativo = mais rápido
       ...
   }
   ```

### 5. "ModuleNotFoundError"

**Sintoma:** Erro dizendo que um módulo não foi encontrado.

**Solução:**

```bash
# Reinstale todas as dependências
pip install -r requirements.txt

# Ou manualmente:
pip install requests faster-whisper sounddevice numpy pyttsx3
```

---

## 📋 Verificação Completa do Sistema

Execute este script para diagnosticar todos os componentes:

```bash
python test_modules.py
```

Isso verificará:
- ✅ Ollama está rodando?
- ✅ Modelo existe?
- ✅ Whisper funciona?
- ✅ TTS funciona?

---

## 🚀 Comandos Úteis do Ollama

### Listar modelos instalados:
```bash
ollama list
```

### Baixar outros modelos populares:
```bash
# Modelo pequeno e rápido (1.4GB)
ollama pull tinyllama

# Modelo médio, bom balanço (4GB)
ollama pull llama2

# Modelo maior e mais inteligente (4GB)
ollama pull mistral

# Modelo avançado (26GB - requer GPU)
ollama pull llama2:70b
```

### Remover um modelo:
```bash
ollama rm llama2
```

### Testar um modelo:
```bash
ollama run llama2 "Olá, como você está?"
```

### Ver uso de memória:
```bash
ollama ps
```

---

## 🔧 Configuração Avançada

### Mudar o modelo padrão

Edite `config.py`:

```python
OLLAMA_CONFIG = {
    "model": "mistral",  # Mude aqui
    "temperature": 0.7,
}
```

### Acelerar Whisper (se tiver GPU NVIDIA)

Edite `config.py`:

```python
WHISPER_CONFIG = {
    "model_size": "tiny",  # Use "tiny" para mais velocidade
    "device": "cuda",      # Use GPU
    "compute_type": "float16",
}
```

### Ajustar velocidade da voz

Edite `config.py`:

```python
TTS_CONFIG = {
    "rate": 180,  # Mais rápido (padrão: 150)
    "volume": 1.0,
}
```

---

## ❓ Ainda com problemas?

### Verifique os logs:

A aplicação imprime informações detalhadas no console. Procure por:
- Mensagens de erro em vermelho (❌)
- Avisos em amarelo (⚠️)
- Status de inicialização

### Informações do sistema:

Execute no PowerShell:
```powershell
# Versão do Python
python --version

# Verifique se é 3.8 ou superior

# Versão do Ollama
ollama --version

# Memória disponível
systeminfo | findstr /C:"Memória"
```

### Requisitos mínimos:
- **Python:** 3.8 ou superior
- **RAM:** 8GB mínimo, 16GB recomendado
- **Espaço em disco:** 10GB para modelos
- **Internet:** Necessária para download inicial dos modelos

---

## 📞 Checklist de Diagnóstico

Antes de reportar um problema, verifique:

- [ ] Python 3.8+ instalado
- [ ] Ollama instalado e executando
- [ ] Pelo menos um modelo baixado (`ollama list`)
- [ ] Dependências instaladas (`pip list`)
- [ ] Portas não bloqueadas (11434 para Ollama)
- [ ] Executou `test_modules.py` com sucesso
- [ ] Tentou reiniciar o computador

---

**💡 Dica:** Mantenha o Ollama sempre aberto em segundo plano para a aplicação funcionar corretamente!
