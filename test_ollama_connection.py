"""
Script de Teste Abrangente para Conexão e Detecção de Modelos do Ollama
Testa TODOS os cenários possíveis
"""

import requests
import json
import sys
from typing import Dict, List, Tuple


class OllamaConnectionTester:
    """Classe para testar conexão e detecção de modelos do Ollama"""
    
    def __init__(self):
        self.base_url = "http://localhost:11434"
        self.results = []
    
    def print_header(self, text: str):
        """Imprime um cabeçalho formatado"""
        print("\n" + "="*70)
        print(f"  {text}")
        print("="*70)
    
    def print_test(self, test_name: str, passed: bool, details: str = ""):
        """Imprime resultado de um teste"""
        status = "✅ PASSOU" if passed else "❌ FALHOU"
        print(f"\n{status}: {test_name}")
        if details:
            print(f"   Detalhes: {details}")
        self.results.append((test_name, passed, details))
    
    def test_1_ollama_server_running(self) -> bool:
        """Teste 1: Verifica se o servidor Ollama está rodando"""
        self.print_header("TESTE 1: Verificar se Ollama está rodando")
        
        try:
            response = requests.get(f"{self.base_url}/", timeout=5)
            # Ollama retorna 200 ou 404 quando está rodando
            if response.status_code in [200, 404]:
                self.print_test(
                    "Servidor Ollama rodando",
                    True,
                    f"Status code: {response.status_code}"
                )
                return True
            else:
                self.print_test(
                    "Servidor Ollama rodando",
                    False,
                    f"Status code inesperado: {response.status_code}"
                )
                return False
        except requests.exceptions.ConnectionError:
            self.print_test(
                "Servidor Ollama rodando",
                False,
                "Não foi possível conectar. Ollama não está rodando."
            )
            return False
        except Exception as e:
            self.print_test(
                "Servidor Ollama rodando",
                False,
                f"Erro: {str(e)}"
            )
            return False
    
    def test_2_api_tags_endpoint(self) -> Tuple[bool, Dict]:
        """Teste 2: Verifica se o endpoint /api/tags funciona"""
        self.print_header("TESTE 2: Verificar endpoint /api/tags")
        
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            
            if response.status_code == 200:
                try:
                    data = response.json()
                    self.print_test(
                        "Endpoint /api/tags acessível",
                        True,
                        f"Retornou JSON válido. Keys: {list(data.keys())}"
                    )
                    
                    # Mostra a estrutura completa da resposta
                    print(f"\n📋 Estrutura da resposta:")
                    print(json.dumps(data, indent=2, ensure_ascii=False))
                    
                    return True, data
                except json.JSONDecodeError:
                    self.print_test(
                        "Endpoint /api/tags acessível",
                        False,
                        "Resposta não é JSON válido"
                    )
                    return False, {}
            else:
                self.print_test(
                    "Endpoint /api/tags acessível",
                    False,
                    f"Status code: {response.status_code}"
                )
                return False, {}
                
        except Exception as e:
            self.print_test(
                "Endpoint /api/tags acessível",
                False,
                f"Erro: {str(e)}"
            )
            return False, {}
    
    def test_3_parse_models(self, data: Dict) -> List[str]:
        """Teste 3: Tenta extrair lista de modelos do JSON"""
        self.print_header("TESTE 3: Extrair lista de modelos")
        
        if not data:
            self.print_test(
                "Extrair modelos",
                False,
                "Nenhum dado para processar"
            )
            return []
        
        # Verifica se tem a chave 'models'
        if "models" not in data:
            self.print_test(
                "Extrair modelos",
                False,
                f"Chave 'models' não encontrada. Keys disponíveis: {list(data.keys())}"
            )
            return []
        
        models_data = data.get("models")
        
        # Verifica se models é None
        if models_data is None:
            self.print_test(
                "Extrair modelos",
                True,
                "A chave 'models' existe mas é None (sem modelos instalados)"
            )
            return []
        
        # Verifica se models é uma lista
        if not isinstance(models_data, list):
            self.print_test(
                "Extrair modelos",
                False,
                f"'models' não é uma lista. Tipo: {type(models_data)}"
            )
            return []
        
        # Verifica se a lista está vazia
        if len(models_data) == 0:
            self.print_test(
                "Extrair modelos",
                True,
                "Lista de modelos está vazia (sem modelos instalados)"
            )
            return []
        
        # Tenta extrair nomes dos modelos
        try:
            model_names = []
            for model in models_data:
                if not isinstance(model, dict):
                    self.print_test(
                        "Extrair modelos",
                        False,
                        f"Item do modelo não é dict. Tipo: {type(model)}"
                    )
                    return []
                
                name = model.get("name", "")
                if name:
                    # Remove a tag (ex: llama2:latest -> llama2)
                    base_name = name.split(":")[0]
                    model_names.append(base_name)
                    print(f"   • Modelo encontrado: {name} (base: {base_name})")
                    print(f"     Tamanho: {model.get('size', 0) / (1024**3):.2f} GB")
            
            if model_names:
                self.print_test(
                    "Extrair modelos",
                    True,
                    f"Encontrados {len(model_names)} modelos: {', '.join(model_names)}"
                )
            else:
                self.print_test(
                    "Extrair modelos",
                    False,
                    "Nenhum modelo com nome válido encontrado"
                )
            
            return model_names
            
        except Exception as e:
            self.print_test(
                "Extrair modelos",
                False,
                f"Erro ao processar modelos: {str(e)}"
            )
            return []
    
    def test_4_test_model_generation(self, model_name: str = "llama2") -> bool:
        """Teste 4: Testa geração de texto com um modelo"""
        self.print_header(f"TESTE 4: Testar geração com modelo '{model_name}'")
        
        url = f"{self.base_url}/api/generate"
        headers = {"Content-Type": "application/json"}
        payload = {
            "model": model_name,
            "prompt": "Diga apenas 'Olá' em português.",
            "stream": False
        }
        
        try:
            print(f"   Enviando requisição para {url}...")
            print(f"   Modelo: {model_name}")
            
            response = requests.post(
                url,
                headers=headers,
                data=json.dumps(payload),
                timeout=30
            )
            
            print(f"   Status code: {response.status_code}")
            
            if response.status_code == 200:
                try:
                    result = response.json()
                    bot_response = result.get("response", "").strip()
                    
                    self.print_test(
                        f"Geração com modelo '{model_name}'",
                        True,
                        f"Resposta: '{bot_response}'"
                    )
                    return True
                    
                except json.JSONDecodeError:
                    self.print_test(
                        f"Geração com modelo '{model_name}'",
                        False,
                        "Resposta não é JSON válido"
                    )
                    return False
                    
            elif response.status_code == 404:
                self.print_test(
                    f"Geração com modelo '{model_name}'",
                    False,
                    f"Modelo '{model_name}' não encontrado (404)"
                )
                return False
            else:
                self.print_test(
                    f"Geração com modelo '{model_name}'",
                    False,
                    f"Erro HTTP {response.status_code}: {response.text[:200]}"
                )
                return False
                
        except requests.exceptions.Timeout:
            self.print_test(
                f"Geração com modelo '{model_name}'",
                False,
                "Timeout - modelo demorou muito para responder"
            )
            return False
        except Exception as e:
            self.print_test(
                f"Geração com modelo '{model_name}'",
                False,
                f"Erro: {str(e)}"
            )
            return False
    
    def test_5_integration_with_code(self) -> bool:
        """Teste 5: Testa integração com o código atual do projeto"""
        self.print_header("TESTE 5: Integração com código do projeto")
        
        try:
            # Importa o módulo local_llm
            from modules.local_llm import LocalLLM
            
            llm = LocalLLM()
            
            # Teste 5.1: check_connection()
            connection_ok = llm.check_connection()
            self.print_test(
                "LocalLLM.check_connection()",
                connection_ok,
                "Conexão com Ollama detectada" if connection_ok else "Falha ao conectar"
            )
            
            if not connection_ok:
                return False
            
            # Teste 5.2: list_available_models()
            models = llm.list_available_models()
            self.print_test(
                "LocalLLM.list_available_models()",
                True,
                f"Retornou {len(models)} modelo(s): {', '.join(models) if models else 'nenhum'}"
            )
            
            # Teste 5.3: check_model_exists()
            model_exists = llm.check_model_exists()
            self.print_test(
                f"LocalLLM.check_model_exists() para '{llm.model}'",
                model_exists,
                f"Modelo '{llm.model}' {'encontrado' if model_exists else 'NÃO encontrado'}"
            )
            
            # Teste 5.4: get_response() (se modelo existe)
            if model_exists:
                response = llm.get_response("Olá!")
                is_valid = response and not response.startswith("❌")
                self.print_test(
                    "LocalLLM.get_response()",
                    is_valid,
                    f"Resposta: {response[:100]}..." if is_valid else response
                )
            else:
                print("\n⚠️ Pulando teste de get_response() pois modelo não existe")
            
            return True
            
        except ImportError as e:
            self.print_test(
                "Integração com código do projeto",
                False,
                f"Erro ao importar módulo: {str(e)}"
            )
            return False
        except Exception as e:
            self.print_test(
                "Integração com código do projeto",
                False,
                f"Erro: {str(e)}"
            )
            return False
    
    def print_summary(self):
        """Imprime resumo de todos os testes"""
        self.print_header("RESUMO DOS TESTES")
        
        total = len(self.results)
        passed = sum(1 for _, p, _ in self.results if p)
        failed = total - passed
        
        print(f"\n📊 Total de testes: {total}")
        print(f"✅ Passaram: {passed}")
        print(f"❌ Falharam: {failed}")
        print(f"\n{'='*70}")
        
        if failed == 0:
            print("🎉 TODOS OS TESTES PASSARAM!")
        else:
            print("⚠️ ALGUNS TESTES FALHARAM - veja detalhes acima")
        
        print(f"{'='*70}\n")
        
        return failed == 0
    
    def run_all_tests(self):
        """Executa todos os testes em sequência"""
        print("\n" + "🚀"*35)
        print(" "*20 + "TESTE ABRANGENTE DO OLLAMA")
        print("🚀"*35)
        
        # Teste 1: Servidor rodando?
        server_ok = self.test_1_ollama_server_running()
        
        if not server_ok:
            print("\n❌ Ollama não está rodando. Não é possível continuar os testes.")
            print("\n💡 Solução:")
            print("   1. Abra o aplicativo Ollama")
            print("   2. Ou execute no terminal: ollama serve")
            self.print_summary()
            return False
        
        # Teste 2: Endpoint /api/tags
        tags_ok, data = self.test_2_api_tags_endpoint()
        
        if not tags_ok:
            print("\n❌ Endpoint /api/tags não está funcionando corretamente.")
            self.print_summary()
            return False
        
        # Teste 3: Parsear modelos
        models = self.test_3_parse_models(data)
        
        # Teste 4: Testar geração (se houver modelos)
        if models:
            for model in models[:2]:  # Testa até 2 modelos
                self.test_4_test_model_generation(model)
        else:
            print("\n⚠️ Nenhum modelo instalado. Pulando teste de geração.")
            print("\n💡 Para instalar um modelo:")
            print("   ollama pull llama2")
        
        # Teste 5: Integração com código
        self.test_5_integration_with_code()
        
        # Resumo final
        all_passed = self.print_summary()
        
        # Recomendações finais
        if not models:
            self.print_header("AÇÕES RECOMENDADAS")
            print("\n⚠️ Você não tem nenhum modelo instalado!")
            print("\n📝 Execute um dos seguintes comandos:")
            print("   ollama pull llama2        # Modelo padrão (4GB)")
            print("   ollama pull mistral       # Alternativa (4GB)")
            print("   ollama pull tinyllama     # Modelo pequeno (637MB)")
            print("\n" + "="*70 + "\n")
        
        return all_passed


def main():
    """Função principal"""
    tester = OllamaConnectionTester()
    success = tester.run_all_tests()
    
    print("\nPressione Enter para sair...")
    input()
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
