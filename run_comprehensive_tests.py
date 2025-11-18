"""
Script de Testes Automatizados
Testa todos os cenários possíveis do Ollama usando o mock server
"""

import subprocess
import time
import sys
import os
import signal
import requests

# Adiciona o diretório ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


class ComprehensiveTester:
    """Classe para executar testes abrangentes"""
    
    def __init__(self):
        self.mock_process = None
        self.all_results = []
    
    def print_header(self, text: str, char: str = "="):
        """Imprime cabeçalho formatado"""
        print("\n" + char*70)
        print(f"  {text}")
        print(char*70)
    
    def start_mock_server(self, scenario: str) -> bool:
        """Inicia o servidor mock com um cenário específico"""
        print(f"\n🚀 Iniciando mock server (cenário: {scenario})...")
        
        try:
            # Mata qualquer processo na porta 11434
            self.stop_mock_server()
            time.sleep(1)
            
            # Inicia o mock server em background
            self.mock_process = subprocess.Popen(
                [sys.executable, "mock_ollama_server.py", scenario],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                cwd=os.path.dirname(os.path.abspath(__file__))
            )
            
            # Espera o servidor iniciar
            max_attempts = 10
            for i in range(max_attempts):
                try:
                    response = requests.get("http://localhost:11434/", timeout=1)
                    if response.status_code == 200:
                        print(f"✅ Mock server iniciado (tentativa {i+1}/{max_attempts})")
                        time.sleep(0.5)  # Pequena pausa adicional
                        return True
                except:
                    time.sleep(0.5)
            
            print(f"❌ Mock server não iniciou após {max_attempts} tentativas")
            return False
            
        except Exception as e:
            print(f"❌ Erro ao iniciar mock server: {e}")
            return False
    
    def stop_mock_server(self):
        """Para o servidor mock"""
        if self.mock_process:
            try:
                self.mock_process.terminate()
                self.mock_process.wait(timeout=5)
            except:
                try:
                    self.mock_process.kill()
                except:
                    pass
            self.mock_process = None
        
        # Tenta matar qualquer processo Flask na porta 11434
        try:
            subprocess.run(
                ["pkill", "-f", "mock_ollama_server.py"],
                timeout=2,
                capture_output=True
            )
        except:
            pass
    
    def test_scenario_1_no_models(self):
        """Cenário 1: Ollama rodando SEM modelos"""
        self.print_header("CENÁRIO 1: Ollama Rodando SEM Modelos", "🔴")
        
        if not self.start_mock_server("no_models"):
            print("❌ Não foi possível iniciar o servidor para este teste")
            return False
        
        try:
            from modules.local_llm import LocalLLM
            
            # Força recarregar o módulo
            import importlib
            import modules.local_llm as llm_module
            importlib.reload(llm_module)
            from modules.local_llm import LocalLLM
            
            llm = LocalLLM()
            
            # Teste 1.1: Conexão deve estar OK
            print("\n📌 Teste 1.1: Verificar conexão")
            connection_ok = llm.check_connection()
            print(f"   check_connection(): {connection_ok}")
            assert connection_ok, "Conexão deveria estar OK"
            print("   ✅ PASSOU")
            
            # Teste 1.2: Lista de modelos deve estar vazia
            print("\n📌 Teste 1.2: Listar modelos")
            models = llm.list_available_models()
            print(f"   list_available_models(): {models}")
            assert len(models) == 0, "Lista deveria estar vazia"
            print("   ✅ PASSOU")
            
            # Teste 1.3: check_model_exists deve retornar False
            print("\n📌 Teste 1.3: Verificar se modelo existe")
            model_exists = llm.check_model_exists()
            print(f"   check_model_exists(): {model_exists}")
            assert not model_exists, "Modelo não deveria existir"
            print("   ✅ PASSOU")
            
            # Teste 1.4: get_response deve retornar mensagem clara
            print("\n📌 Teste 1.4: Tentar obter resposta")
            response = llm.get_response("Teste")
            print(f"   Resposta:\n{response}")
            assert "❌" in response, "Resposta deveria indicar erro"
            assert "nenhum modelo" in response.lower(), "Deve mencionar falta de modelos"
            assert "ollama pull" in response.lower(), "Deve sugerir instalação"
            print("   ✅ PASSOU")
            
            print("\n" + "="*70)
            print("✅ CENÁRIO 1: TODOS OS TESTES PASSARAM")
            print("="*70)
            self.all_results.append(("Cenário 1: Sem Modelos", True))
            return True
            
        except AssertionError as e:
            print(f"\n❌ FALHA: {e}")
            self.all_results.append(("Cenário 1: Sem Modelos", False))
            return False
        except Exception as e:
            print(f"\n❌ ERRO INESPERADO: {e}")
            import traceback
            traceback.print_exc()
            self.all_results.append(("Cenário 1: Sem Modelos", False))
            return False
        finally:
            self.stop_mock_server()
            time.sleep(1)
    
    def test_scenario_2_with_models(self):
        """Cenário 2: Ollama rodando COM modelos"""
        self.print_header("CENÁRIO 2: Ollama Rodando COM Modelos", "🟢")
        
        if not self.start_mock_server("with_models"):
            print("❌ Não foi possível iniciar o servidor para este teste")
            return False
        
        try:
            # Força recarregar o módulo
            import importlib
            import modules.local_llm as llm_module
            importlib.reload(llm_module)
            from modules.local_llm import LocalLLM
            
            llm = LocalLLM()
            
            # Teste 2.1: Conexão deve estar OK
            print("\n📌 Teste 2.1: Verificar conexão")
            connection_ok = llm.check_connection()
            print(f"   check_connection(): {connection_ok}")
            assert connection_ok, "Conexão deveria estar OK"
            print("   ✅ PASSOU")
            
            # Teste 2.2: Lista de modelos deve conter modelos
            print("\n📌 Teste 2.2: Listar modelos")
            models = llm.list_available_models()
            print(f"   list_available_models(): {models}")
            assert len(models) > 0, "Lista deveria conter modelos"
            assert "llama2" in models, "Deveria conter llama2"
            assert "mistral" in models, "Deveria conter mistral"
            assert "tinyllama" in models, "Deveria conter tinyllama"
            print("   ✅ PASSOU")
            
            # Teste 2.3: check_model_exists deve retornar True para llama2
            print("\n📌 Teste 2.3: Verificar se modelo configurado existe")
            llm.model = "llama2"
            model_exists = llm.check_model_exists()
            print(f"   check_model_exists() para 'llama2': {model_exists}")
            assert model_exists, "llama2 deveria existir"
            print("   ✅ PASSOU")
            
            # Teste 2.4: check_model_exists deve retornar False para modelo inexistente
            print("\n📌 Teste 2.4: Verificar modelo inexistente")
            llm.model = "gpt4"
            model_exists = llm.check_model_exists()
            print(f"   check_model_exists() para 'gpt4': {model_exists}")
            assert not model_exists, "gpt4 não deveria existir"
            print("   ✅ PASSOU")
            
            # Teste 2.5: get_response com modelo inexistente
            print("\n📌 Teste 2.5: Tentar resposta com modelo inexistente")
            llm.model = "modelo_inexistente"
            response = llm.get_response("Teste")
            print(f"   Resposta:\n{response}")
            assert "❌" in response, "Resposta deveria indicar erro"
            assert "não encontrado" in response.lower(), "Deve mencionar modelo não encontrado"
            assert "llama2" in response or "mistral" in response, "Deve listar modelos disponíveis"
            print("   ✅ PASSOU")
            
            # Teste 2.6: get_response com modelo existente
            print("\n📌 Teste 2.6: Obter resposta com modelo válido")
            llm.model = "llama2"
            llm.clear_history()
            response = llm.get_response("Olá!")
            print(f"   Resposta: {response}")
            assert response, "Deveria retornar uma resposta"
            assert "❌" not in response, "Não deveria ter erro"
            print("   ✅ PASSOU")
            
            print("\n" + "="*70)
            print("✅ CENÁRIO 2: TODOS OS TESTES PASSARAM")
            print("="*70)
            self.all_results.append(("Cenário 2: Com Modelos", True))
            return True
            
        except AssertionError as e:
            print(f"\n❌ FALHA: {e}")
            self.all_results.append(("Cenário 2: Com Modelos", False))
            return False
        except Exception as e:
            print(f"\n❌ ERRO INESPERADO: {e}")
            import traceback
            traceback.print_exc()
            self.all_results.append(("Cenário 2: Com Modelos", False))
            return False
        finally:
            self.stop_mock_server()
            time.sleep(1)
    
    def test_scenario_3_server_down(self):
        """Cenário 3: Ollama NÃO está rodando"""
        self.print_header("CENÁRIO 3: Ollama NÃO Rodando", "⚫")
        
        # Garante que o servidor está parado
        self.stop_mock_server()
        time.sleep(1)
        
        try:
            # Força recarregar o módulo
            import importlib
            import modules.local_llm as llm_module
            importlib.reload(llm_module)
            from modules.local_llm import LocalLLM
            
            llm = LocalLLM()
            
            # Teste 3.1: Conexão deve falhar
            print("\n📌 Teste 3.1: Verificar conexão")
            connection_ok = llm.check_connection()
            print(f"   check_connection(): {connection_ok}")
            assert not connection_ok, "Conexão deveria falhar"
            print("   ✅ PASSOU")
            
            # Teste 3.2: Lista de modelos deve estar vazia
            print("\n📌 Teste 3.2: Listar modelos")
            models = llm.list_available_models()
            print(f"   list_available_models(): {models}")
            assert len(models) == 0, "Lista deveria estar vazia"
            print("   ✅ PASSOU")
            
            # Teste 3.3: get_response deve retornar mensagem clara
            print("\n📌 Teste 3.3: Tentar obter resposta")
            response = llm.get_response("Teste")
            print(f"   Resposta:\n{response}")
            assert "❌" in response, "Resposta deveria indicar erro"
            assert "não está rodando" in response.lower(), "Deve mencionar que Ollama não está rodando"
            assert "ollama serve" in response.lower() or "aplicativo ollama" in response.lower(), "Deve sugerir como iniciar"
            print("   ✅ PASSOU")
            
            print("\n" + "="*70)
            print("✅ CENÁRIO 3: TODOS OS TESTES PASSARAM")
            print("="*70)
            self.all_results.append(("Cenário 3: Servidor Parado", True))
            return True
            
        except AssertionError as e:
            print(f"\n❌ FALHA: {e}")
            self.all_results.append(("Cenário 3: Servidor Parado", False))
            return False
        except Exception as e:
            print(f"\n❌ ERRO INESPERADO: {e}")
            import traceback
            traceback.print_exc()
            self.all_results.append(("Cenário 3: Servidor Parado", False))
            return False
    
    def print_final_summary(self):
        """Imprime resumo final de todos os testes"""
        self.print_header("RESUMO FINAL DE TODOS OS TESTES", "🎯")
        
        total = len(self.all_results)
        passed = sum(1 for _, p in self.all_results if p)
        failed = total - passed
        
        print("\n📊 Resultados:")
        for test_name, passed_test in self.all_results:
            status = "✅ PASSOU" if passed_test else "❌ FALHOU"
            print(f"   {status}: {test_name}")
        
        print(f"\n📈 Estatísticas:")
        print(f"   Total de cenários: {total}")
        print(f"   Passaram: {passed}")
        print(f"   Falharam: {failed}")
        
        print("\n" + "="*70)
        if failed == 0:
            print("🎉 PERFEITO! TODOS OS CENÁRIOS PASSARAM!")
            print("✅ O código está funcionando corretamente!")
        else:
            print("⚠️ ALGUNS CENÁRIOS FALHARAM")
            print("❌ Revise os erros acima")
        print("="*70 + "\n")
        
        return failed == 0
    
    def run_all_tests(self):
        """Executa todos os testes"""
        print("\n" + "🎯"*35)
        print(" "*15 + "TESTES ABRANGENTES DO OLLAMA")
        print("🎯"*35)
        
        try:
            # Cenário 1: Sem modelos
            self.test_scenario_1_no_models()
            
            # Cenário 2: Com modelos
            self.test_scenario_2_with_models()
            
            # Cenário 3: Servidor parado
            self.test_scenario_3_server_down()
            
            # Resumo final
            all_passed = self.print_final_summary()
            
            return all_passed
            
        except KeyboardInterrupt:
            print("\n\n⚠️ Testes interrompidos pelo usuário")
            return False
        finally:
            # Garante que o servidor mock é parado
            self.stop_mock_server()


def main():
    """Função principal"""
    tester = ComprehensiveTester()
    
    try:
        success = tester.run_all_tests()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Erro fatal: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
