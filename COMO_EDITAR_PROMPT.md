# 📝 Como Editar o Prompt do Agente

## 🎯 Localização do Prompt

O prompt do sistema que controla como o agente responde está localizado no arquivo:

```
📁 tts_stt_project/
   └── config.py (LINHA 46)
```

## ✏️ Como Editar

### 1️⃣ Abra o arquivo config.py

Localize a seção `CHAT_CONFIG` no final do arquivo:

```python
# Configurações de Chat
CHAT_CONFIG = {
    "max_history": 10,
    "system_prompt": "Você é um assistente virtual prestativo e amigável. Responda de forma clara e concisa.",
}
```

### 2️⃣ Modifique o campo "system_prompt"

Este é o texto que define o comportamento do bot. Você pode alterá-lo para qualquer coisa que desejar.

#### 📋 Exemplos de Prompts:

**Para um assistente formal:**
```python
"system_prompt": "Você é um assistente executivo profissional. Responda de forma objetiva, clara e formal.",
```

**Para um tutor educacional:**
```python
"system_prompt": "Você é um professor paciente e didático. Explique conceitos de forma simples e use exemplos práticos. Sempre pergunte se o aluno entendeu.",
```

**Para um assistente técnico:**
```python
"system_prompt": "Você é um especialista em tecnologia. Forneça respostas técnicas detalhadas, com comandos e exemplos de código quando relevante.",
```

**Para um coach motivacional:**
```python
"system_prompt": "Você é um coach motivacional entusiasta. Inspire e encoraje o usuário com energia positiva, use emojis e seja sempre otimista.",
```

**Para um assistente de saúde:**
```python
"system_prompt": "Você é um assistente de saúde e bem-estar. Ofereça conselhos sobre exercícios, nutrição e hábitos saudáveis. IMPORTANTE: sempre recomende consultar um médico para questões sérias.",
```

### 3️⃣ Salve o arquivo

Após editar o prompt, salve o arquivo `config.py`.

### 4️⃣ Reinicie o bot

Feche o bot completamente e abra novamente para que as mudanças tenham efeito.

```bash
# Se estiver rodando pelo terminal:
python main.py

# Se tiver um .exe:
# Apenas feche e abra novamente
```

## 🎨 Dicas para Criar Bons Prompts

### ✅ Faça:
- Seja específico sobre o comportamento desejado
- Defina o tom (formal, amigável, técnico, etc.)
- Estabeleça limites (o que ele DEVE ou NÃO DEVE fazer)
- Use exemplos se quiser um estilo específico

### ❌ Evite:
- Prompts muito longos (mantenha em 2-3 frases)
- Instruções contraditórias
- Linguagem ambígua

## 🔧 Outras Configurações Úteis

No mesmo arquivo `config.py`, você também pode ajustar:

### Memória de Conversação
```python
"max_history": 10,  # Quantas mensagens o bot lembra
```
- **Valores baixos (5)**: Bot esquece rápido, usa menos memória
- **Valores altos (20)**: Bot lembra mais contexto, usa mais memória

### Criatividade do Bot (OLLAMA_CONFIG)
```python
"temperature": 0.7,  # 0.0 = conservador, 1.0 = criativo
```
- **0.0 - 0.3**: Respostas consistentes e previsíveis (ideal para informações factuais)
- **0.4 - 0.7**: Equilíbrio (recomendado)
- **0.8 - 1.0**: Respostas criativas e variadas (pode gerar respostas inusitadas)

### Modelo de Linguagem
```python
"model": "llama2",  # Modelos disponíveis: llama2, mixtral, mistral, etc.
```

## 🆘 Resolução de Problemas

### O bot não está respondendo como esperado?
1. Verifique se salvou o arquivo `config.py`
2. Certifique-se de que reiniciou o bot
3. Tente simplificar o prompt
4. Aumente ou diminua a `temperature`

### O bot não lembra conversas anteriores?
- Aumente o valor de `max_history` em `CHAT_CONFIG`

### O bot está muito lento?
- Use um modelo menor: `"model": "tinyllama"`
- Reduza o `max_history`

## 📚 Recursos Adicionais

- **Modelos disponíveis**: https://ollama.com/library
- **Guia de prompts**: https://platform.openai.com/docs/guides/prompt-engineering

---

**💡 Dica Final:** Experimente diferentes prompts! Não há problema em testar várias versões até encontrar o comportamento ideal para suas necessidades.
