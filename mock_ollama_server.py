"""
Mock Server do Ollama para Testes
Simula o comportamento da API do Ollama em diferentes cenários
"""

from flask import Flask, jsonify, request
import sys
import time

app = Flask(__name__)

# Configuração do cenário de teste
# Opções: "no_models", "with_models", "slow_response"
TEST_SCENARIO = "with_models"

# Modelos simulados
MOCK_MODELS = {
    "no_models": [],
    "with_models": [
        {
            "name": "llama2:latest",
            "size": 3826793677,
            "digest": "78e26419b4469263f75331927a00a0284ef6544c1975b826b15abdaef17bb962",
            "modified_at": "2024-01-15T10:30:00Z"
        },
        {
            "name": "mistral:latest",
            "size": 4109865159,
            "digest": "61e88e884507ba5e06c49b40e6226884b2a16e872382dca1ee0e58de56b7f2f9",
            "modified_at": "2024-01-15T11:45:00Z"
        },
        {
            "name": "tinyllama:latest",
            "size": 637000000,
            "digest": "a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6",
            "modified_at": "2024-01-15T12:00:00Z"
        }
    ]
}


@app.route('/')
def root():
    """Endpoint raiz - retorna 200 quando servidor está up"""
    return "Ollama is running", 200


@app.route('/api/tags', methods=['GET'])
def list_models():
    """Lista todos os modelos disponíveis"""
    
    # Simula delay se configurado
    if TEST_SCENARIO == "slow_response":
        time.sleep(10)
    
    models = MOCK_MODELS.get(TEST_SCENARIO, [])
    
    return jsonify({
        "models": models
    }), 200


@app.route('/api/generate', methods=['POST'])
def generate():
    """Gera resposta do modelo"""
    
    data = request.get_json()
    model = data.get("model", "")
    prompt = data.get("prompt", "")
    stream = data.get("stream", False)
    
    # Verifica se o modelo existe
    models = MOCK_MODELS.get(TEST_SCENARIO, [])
    model_names = [m["name"].split(":")[0] for m in models]
    
    if not any(model in name or name in model for name in model_names):
        return jsonify({
            "error": f"model '{model}' not found"
        }), 404
    
    # Simula resposta
    if "olá" in prompt.lower() or "hello" in prompt.lower():
        response_text = "Olá! Como posso ajudar você hoje?"
    elif "quem é você" in prompt.lower() or "who are you" in prompt.lower():
        response_text = "Sou um assistente virtual offline rodando com Ollama!"
    else:
        response_text = f"Entendi sua mensagem: '{prompt}'. Como posso ajudar?"
    
    # Simula delay
    if TEST_SCENARIO == "slow_response":
        time.sleep(3)
    
    return jsonify({
        "model": model,
        "created_at": "2024-01-15T12:00:00Z",
        "response": response_text,
        "done": True
    }), 200


def print_instructions():
    """Imprime instruções de uso"""
    print("\n" + "="*70)
    print("  MOCK SERVER DO OLLAMA")
    print("="*70)
    print(f"\n✅ Servidor iniciado em: http://localhost:11434")
    print(f"📋 Cenário atual: {TEST_SCENARIO}")
    
    if TEST_SCENARIO == "no_models":
        print("\n⚠️ Cenário: SEM MODELOS")
        print("   O servidor está rodando mas não tem nenhum modelo instalado.")
    elif TEST_SCENARIO == "with_models":
        models = MOCK_MODELS["with_models"]
        print(f"\n✅ Cenário: COM MODELOS ({len(models)} modelos)")
        for model in models:
            name = model["name"]
            size_gb = model["size"] / (1024**3)
            print(f"   • {name} ({size_gb:.2f} GB)")
    elif TEST_SCENARIO == "slow_response":
        print("\n⏱️ Cenário: RESPOSTA LENTA")
        print("   O servidor simula delays longos nas respostas.")
    
    print("\n💡 Para alterar o cenário:")
    print("   1. Pare o servidor (Ctrl+C)")
    print("   2. Edite TEST_SCENARIO no arquivo")
    print("   3. Execute novamente")
    
    print("\n🧪 Para testar:")
    print("   python test_ollama_connection.py")
    print("   python diagnose_ollama.py")
    print("   python main.py")
    
    print("\n" + "="*70)
    print("Pressione Ctrl+C para parar o servidor")
    print("="*70 + "\n")


if __name__ == "__main__":
    # Verifica se foi passado um argumento para o cenário
    if len(sys.argv) > 1:
        scenario = sys.argv[1]
        if scenario in ["no_models", "with_models", "slow_response"]:
            TEST_SCENARIO = scenario
        else:
            print(f"❌ Cenário inválido: {scenario}")
            print("💡 Cenários disponíveis: no_models, with_models, slow_response")
            sys.exit(1)
    
    print_instructions()
    
    # Inicia o servidor
    try:
        app.run(host='localhost', port=11434, debug=False)
    except KeyboardInterrupt:
        print("\n\n👋 Servidor mock encerrado.")
    except Exception as e:
        print(f"\n❌ Erro ao iniciar servidor: {e}")
        print("💡 Verifique se a porta 11434 já está em uso (Ollama real rodando?)")
