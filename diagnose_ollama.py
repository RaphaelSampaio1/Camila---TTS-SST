"""
Script de Diagnóstico do Ollama
Verifica se tudo está configurado corretamente
"""

import requests
import sys
import json

def check_ollama_running():
    """Verifica se o Ollama está rodando"""
    print("🔍 Verificando se Ollama está rodando...")
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✅ Ollama está rodando!")
            return True
        else:
            print(f"⚠️ Ollama respondeu com código: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Ollama NÃO está rodando!")
        print("\n💡 Solução:")
        print("   1. Abra o aplicativo Ollama")
        print("   2. Ou execute no terminal: ollama serve")
        return False
    except Exception as e:
        print(f"❌ Erro ao conectar: {e}")
        return False

def list_models():
    """Lista todos os modelos disponíveis"""
    print("\n📋 Verificando modelos instalados...")
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        
        if response.status_code != 200:
            print(f"⚠️ Erro ao listar modelos: Status {response.status_code}")
            return []
        
        # Parseia o JSON
        try:
            data = response.json()
        except json.JSONDecodeError:
            print("⚠️ Erro: Resposta não é JSON válido")
            return []
        
        # Verifica se tem a chave 'models'
        if "models" not in data:
            print("⚠️ Erro: Resposta não contém chave 'models'")
            return []
        
        models_data = data.get("models")
        
        # Verifica se models é None ou não é lista
        if models_data is None or not isinstance(models_data, list):
            print("❌ Nenhum modelo instalado!")
            print("\n💡 Solução:")
            print("   Execute: ollama pull llama2")
            return []
        
        # Verifica se a lista está vazia
        if len(models_data) == 0:
            print("❌ Nenhum modelo instalado!")
            print("\n💡 Solução:")
            print("   Execute: ollama pull llama2")
            return []
        
        # Extrai nomes dos modelos
        print(f"✅ Encontrados {len(models_data)} modelo(s):")
        model_names = []
        for model in models_data:
            if not isinstance(model, dict):
                continue
            
            name = model.get("name", "unknown")
            size = model.get("size", 0)
            size_gb = size / (1024**3)
            print(f"   • {name} ({size_gb:.2f} GB)")
            
            # Remove tag de versão
            base_name = name.split(":")[0]
            if base_name and base_name not in model_names:
                model_names.append(base_name)
        
        return model_names
        
    except requests.exceptions.ConnectionError:
        print("❌ Erro de conexão ao listar modelos")
        return []
    except requests.exceptions.Timeout:
        print("❌ Timeout ao listar modelos")
        return []
    except Exception as e:
        print(f"❌ Erro inesperado ao listar modelos: {e}")
        return []

def test_model(model_name="llama2"):
    """Testa se um modelo específico funciona"""
    print(f"\n🧪 Testando modelo '{model_name}'...")
    
    url = "http://localhost:11434/api/generate"
    headers = {"Content-Type": "application/json"}
    data = {
        "model": model_name,
        "prompt": "Diga apenas 'Olá' em português.",
        "stream": False
    }
    
    try:
        print("   Enviando requisição de teste...")
        response = requests.post(
            url, 
            headers=headers, 
            data=json.dumps(data),
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            bot_response = result.get("response", "").strip()
            print(f"✅ Modelo respondeu: '{bot_response}'")
            return True
        elif response.status_code == 404:
            print(f"❌ ERRO 404: Modelo '{model_name}' não encontrado!")
            print("\n💡 Solução:")
            print(f"   Execute: ollama pull {model_name}")
            return False
        else:
            print(f"❌ Erro HTTP {response.status_code}: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print("⏱️ Timeout: Modelo demorou muito para responder")
        print("💡 Tente um modelo menor: ollama pull tinyllama")
        return False
    except Exception as e:
        print(f"❌ Erro ao testar modelo: {e}")
        return False

def check_config():
    """Verifica o arquivo de configuração"""
    print("\n⚙️ Verificando configuração...")
    try:
        from config import OLLAMA_CONFIG
        model = OLLAMA_CONFIG.get("model", "")
        url = OLLAMA_CONFIG.get("url", "")
        
        print(f"   Modelo configurado: {model}")
        print(f"   URL configurada: {url}")
        
        return model
    except ImportError:
        print("⚠️ Arquivo config.py não encontrado")
        return "llama2"
    except Exception as e:
        print(f"⚠️ Erro ao ler config: {e}")
        return "llama2"

def main():
    """Função principal de diagnóstico"""
    print("=" * 60)
    print("  DIAGNÓSTICO DO OLLAMA")
    print("=" * 60)
    
    # 1. Verificar se Ollama está rodando
    if not check_ollama_running():
        print("\n" + "=" * 60)
        print("❌ DIAGNÓSTICO FALHOU: Ollama não está rodando")
        print("=" * 60)
        return False
    
    # 2. Listar modelos
    models = list_models()
    
    # 3. Verificar configuração
    configured_model = check_config()
    
    # 4. Testar modelo configurado
    if models:
        if configured_model in models or any(configured_model in m for m in models):
            test_model(configured_model)
        else:
            print(f"\n⚠️ Modelo configurado '{configured_model}' não está instalado!")
            print(f"💡 Modelos disponíveis: {', '.join(models)}")
            print(f"\n💡 Para instalar: ollama pull {configured_model}")
            
            # Testa o primeiro modelo disponível
            print(f"\n🔄 Testando primeiro modelo disponível: {models[0]}")
            test_model(models[0])
    
    print("\n" + "=" * 60)
    print("  DIAGNÓSTICO COMPLETO")
    print("=" * 60)
    
    # Resumo final
    if models and (configured_model in models or any(configured_model in m for m in models)):
        print("\n✅ TUDO PRONTO! Você pode executar a aplicação.")
        print("\n🚀 Execute: python main.py")
        return True
    else:
        print("\n⚠️ AÇÃO NECESSÁRIA:")
        if not models:
            print("   1. Baixe um modelo: ollama pull llama2")
        else:
            print(f"   1. Baixe o modelo configurado: ollama pull {configured_model}")
            print(f"   2. Ou altere config.py para usar: {models[0]}")
        print("   2. Execute este diagnóstico novamente: python diagnose_ollama.py")
        return False

if __name__ == "__main__":
    success = main()
    input("\nPressione Enter para sair...")
    sys.exit(0 if success else 1)
