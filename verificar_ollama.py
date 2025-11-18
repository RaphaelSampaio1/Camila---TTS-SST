"""
Script de Verificação Rápida do Ollama
Use este script para verificar rapidamente se tudo está funcionando
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.local_llm import LocalLLM


def verificar_rapido():
    """Verificação rápida do status do Ollama"""
    print("\n" + "="*60)
    print("  VERIFICAÇÃO RÁPIDA - OLLAMA")
    print("="*60)
    
    llm = LocalLLM()
    
    # 1. Verifica conexão
    print("\n1️⃣ Verificando conexão com Ollama...")
    if not llm.check_connection():
        print("   ❌ FALHA: Ollama não está rodando")
        print("\n   💡 Solução:")
        print("      • Abra o aplicativo Ollama")
        print("      • Ou execute: ollama serve")
        return False
    print("   ✅ OK: Ollama está rodando")
    
    # 2. Lista modelos
    print("\n2️⃣ Verificando modelos instalados...")
    models = llm.list_available_models()
    if not models:
        print("   ❌ FALHA: Nenhum modelo instalado")
        print("\n   💡 Solução:")
        print("      • Execute: ollama pull llama2")
        return False
    print(f"   ✅ OK: {len(models)} modelo(s) encontrado(s)")
    for model in models:
        print(f"      • {model}")
    
    # 3. Verifica modelo configurado
    print(f"\n3️⃣ Verificando modelo configurado '{llm.model}'...")
    if not llm.check_model_exists():
        print(f"   ❌ FALHA: Modelo '{llm.model}' não encontrado")
        print(f"\n   💡 Solução:")
        print(f"      • Execute: ollama pull {llm.model}")
        print(f"      • Ou use um modelo disponível: {', '.join(models)}")
        return False
    print(f"   ✅ OK: Modelo '{llm.model}' está disponível")
    
    # 4. Teste de geração (opcional e rápido)
    print(f"\n4️⃣ Testando geração de resposta...")
    try:
        llm.clear_history()
        response = llm.get_response("Diga apenas 'OK'")
        if response and not response.startswith("❌"):
            print(f"   ✅ OK: Modelo está respondendo")
            print(f"      Resposta: {response[:50]}...")
        else:
            print(f"   ⚠️ AVISO: Resposta com erro")
            print(f"      {response}")
            return False
    except Exception as e:
        print(f"   ⚠️ ERRO: {str(e)}")
        return False
    
    # Sucesso!
    print("\n" + "="*60)
    print("✅ TUDO FUNCIONANDO PERFEITAMENTE!")
    print("="*60)
    print("\n🚀 Você pode executar a aplicação:")
    print("   python main.py")
    print("\n" + "="*60 + "\n")
    
    return True


if __name__ == "__main__":
    try:
        sucesso = verificar_rapido()
        input("\nPressione Enter para sair...")
        sys.exit(0 if sucesso else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️ Verificação interrompida")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        import traceback
        traceback.print_exc()
        input("\nPressione Enter para sair...")
        sys.exit(1)
