
"""
Script de Teste para Verificar Todos os Módulos
Execute este script para verificar se tudo está funcionando
"""

import sys
import os

print("="*70)
print("  TESTE DE MÓDULOS - CHATBOT OFFLINE")
print("="*70)
print()

# Teste 1: Importações
print("📦 TESTE 1: Verificando importações...")
try:
    from modules.local_llm import LocalLLM
    from modules.text_to_speech import TextToSpeech
    from modules.speech_to_text import SpeechToText
    from modules.gui import ChatbotGUI
    print("✅ Todas as importações bem-sucedidas")
except ImportError as e:
    print(f"❌ Erro de importação: {e}")
    print("Execute: pip install -r requirements.txt")
    sys.exit(1)

print()

# Teste 2: Ollama
print("🤖 TESTE 2: Verificando Ollama...")
llm = LocalLLM()
if llm.check_connection():
    print("✅ Ollama está rodando")
    
    # Verifica modelos disponíveis
    available_models = llm.list_available_models()
    if available_models:
        print(f"   📋 Modelos disponíveis: {', '.join(available_models)}")
    else:
        print("   ⚠️ Nenhum modelo instalado!")
        print("   💡 Execute: ollama pull llama2")
    
    # Verifica se o modelo configurado existe
    if llm.check_model_exists():
        print(f"✅ Modelo '{llm.model}' está disponível")
        
        # Teste de resposta
        print("   Testando resposta do modelo...")
        response = llm.get_response("Diga 'olá'")
        if response and not response.startswith("❌"):
            print(f"✅ Resposta recebida: {response[:50]}...")
        else:
            print(f"⚠️ Resposta com problema: {response}")
    else:
        print(f"❌ Modelo '{llm.model}' não está disponível")
        if available_models:
            print(f"   💡 Use um dos modelos disponíveis ou execute: ollama pull {llm.model}")
        else:
            print(f"   💡 Execute: ollama pull {llm.model}")
else:
    print("❌ Ollama não está rodando")
    print("   💡 Solução: Abra o aplicativo Ollama ou execute 'ollama serve' em outro terminal")

print()

# Teste 3: Text-to-Speech
print("🔊 TESTE 3: Verificando Text-to-Speech...")
tts = TextToSpeech()
if tts.engine:
    print("✅ Engine TTS inicializado")
    
    voices = tts.get_available_voices()
    print(f"   Vozes disponíveis: {len(voices)}")
    
    if voices:
        print("   Primeira voz:", voices[0]['name'][:50])
    
    print("   Testando fala...")
    tts.speak("Teste", blocking=True)
    print("✅ Teste de fala concluído")
else:
    print("❌ Engine TTS não disponível")

print()

# Teste 4: Speech-to-Text
print("🎤 TESTE 4: Verificando Speech-to-Text...")
stt = SpeechToText()
if stt.model:
    print("✅ Modelo Whisper carregado")
    print(f"   Modelo: {stt.model}")
    print("   ⚠️ Teste de gravação DESATIVADO (requer interação)")
else:
    print("❌ Modelo Whisper não carregado")
    print("   Isso pode demorar na primeira execução")

print()

# Teste 5: Dependências
print("📚 TESTE 5: Verificando dependências...")
dependencies = {
    "requests": "requests",
    "faster_whisper": "faster-whisper",
    "sounddevice": "sounddevice",
    "numpy": "numpy",
    "pyttsx3": "pyttsx3",
}

all_ok = True
for module, package in dependencies.items():
    try:
        __import__(module.replace("-", "_"))
        print(f"✅ {package}")
    except ImportError:
        print(f"❌ {package} - Execute: pip install {package}")
        all_ok = False

print()

# Resumo
print("="*70)
print("  RESUMO DOS TESTES")
print("="*70)

issues = []

if not llm.check_connection():
    issues.append("Ollama não está rodando")
elif not llm.check_model_exists():
    issues.append(f"Modelo '{llm.model}' não está instalado - Execute: ollama pull {llm.model}")

if not tts.engine:
    issues.append("TTS não está funcionando")

if not stt.model:
    issues.append("Whisper não carregou")

if not all_ok:
    issues.append("Dependências faltando")

if issues:
    print("\n⚠️ PROBLEMAS ENCONTRADOS:")
    for issue in issues:
        print(f"   • {issue}")
    print("\nVeja README.md seção 'Solução de Problemas'")
else:
    print("\n✅ TUDO OK! Você pode executar: python main.py")

print("="*70)
print()

input("Pressione Enter para sair...")
