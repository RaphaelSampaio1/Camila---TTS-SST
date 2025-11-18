
"""
Módulo de Integração com Ollama (LLM Local)
Responsável por comunicação com o modelo de linguagem local
"""

import requests
import json
from typing import Optional
from config import OLLAMA_CONFIG, CHAT_CONFIG


class LocalLLM:
    """Classe para gerenciar interações com o Ollama"""
    
    def __init__(self):
        self.url = OLLAMA_CONFIG["url"]
        self.model = OLLAMA_CONFIG["model"]
        self.stream = OLLAMA_CONFIG["stream"]
        self.temperature = OLLAMA_CONFIG["temperature"]
        self.chat_history = []
        self.system_prompt = CHAT_CONFIG["system_prompt"]
        self.max_history = CHAT_CONFIG["max_history"]
        
    def check_connection(self) -> bool:
        """
        Verifica se o servidor Ollama está rodando
        
        Returns:
            bool: True se conectado, False caso contrário
        """
        try:
            # Tenta acessar o endpoint /api/tags
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            
            # Ollama retorna 200 quando está funcionando corretamente
            if response.status_code == 200:
                return True
            
            # Se retornou outro código, mas não deu erro de conexão, significa que o servidor está up
            # mas pode haver algum problema
            return False
            
        except requests.exceptions.ConnectionError:
            # Servidor não está rodando
            return False
        except requests.exceptions.Timeout:
            # Servidor está rodando mas não responde a tempo
            return False
        except Exception:
            # Qualquer outro erro
            return False
    
    def list_available_models(self) -> list:
        """
        Lista todos os modelos disponíveis no Ollama
        
        Returns:
            Lista de nomes de modelos ou lista vazia se houver erro
        """
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            
            # Verifica se a requisição foi bem-sucedida
            if response.status_code != 200:
                return []
            
            # Tenta parsear o JSON
            try:
                data = response.json()
            except json.JSONDecodeError:
                return []
            
            # Verifica se a chave 'models' existe
            if "models" not in data:
                return []
            
            models_data = data.get("models")
            
            # Verifica se models é None ou não é uma lista
            if models_data is None or not isinstance(models_data, list):
                return []
            
            # Extrai os nomes dos modelos
            model_names = []
            for model in models_data:
                # Verifica se cada item é um dicionário
                if not isinstance(model, dict):
                    continue
                
                name = model.get("name", "")
                if name:
                    # Remove a tag de versão (ex: llama2:latest -> llama2)
                    # Mas mantém se houver múltiplos dois pontos
                    base_name = name.split(":")[0]
                    if base_name and base_name not in model_names:
                        model_names.append(base_name)
            
            return model_names
            
        except requests.exceptions.ConnectionError:
            return []
        except requests.exceptions.Timeout:
            return []
        except Exception:
            return []
    
    def check_model_exists(self) -> bool:
        """
        Verifica se o modelo configurado está disponível
        
        Returns:
            bool: True se o modelo existe, False caso contrário
        """
        available_models = self.list_available_models()
        return self.model in available_models or any(self.model in m for m in available_models)
    
    def get_response(self, prompt: str) -> Optional[str]:
        """
        Envia um prompt para o Ollama e retorna a resposta
        
        Args:
            prompt: Texto do usuário
            
        Returns:
            Resposta do modelo ou mensagem de erro
        """
        # Verifica se o Ollama está rodando
        if not self.check_connection():
            return (
                "❌ Erro: Ollama não está rodando.\n\n"
                "💡 Soluções:\n"
                "   1. Abra o aplicativo Ollama\n"
                "   2. Ou execute no terminal: ollama serve"
            )
        
        # Verifica se o modelo configurado existe
        if not self.check_model_exists():
            available = self.list_available_models()
            
            if available:
                # Há modelos instalados, mas não o configurado
                models_str = ", ".join(available)
                return (
                    f"❌ Modelo '{self.model}' não encontrado.\n\n"
                    f"📋 Modelos disponíveis: {models_str}\n\n"
                    f"💡 Soluções:\n"
                    f"   1. Baixe o modelo: ollama pull {self.model}\n"
                    f"   2. Ou use um modelo disponível alterando o config.py"
                )
            else:
                # Nenhum modelo instalado
                return (
                    "❌ Nenhum modelo encontrado no Ollama.\n\n"
                    "💡 Instale um modelo primeiro:\n"
                    "   ollama pull llama2        (recomendado)\n"
                    "   ollama pull mistral       (alternativa)\n"
                    "   ollama pull tinyllama     (menor e mais rápido)\n\n"
                    "Após instalar, teste com: python diagnose_ollama.py"
                )
        
        # Adiciona o prompt ao histórico
        self.chat_history.append({"role": "user", "content": prompt})
        
        # Limita o tamanho do histórico
        if len(self.chat_history) > self.max_history * 2:
            self.chat_history = self.chat_history[-self.max_history * 2:]
        
        # Constrói o contexto completo
        full_prompt = self._build_context(prompt)
        
        headers = {"Content-Type": "application/json"}
        data = {
            "model": self.model,
            "prompt": full_prompt,
            "stream": self.stream,
            "options": {
                "temperature": self.temperature
            }
        }
        
        try:
            response = requests.post(
                self.url, 
                headers=headers, 
                data=json.dumps(data),
                timeout=60
            )
            response.raise_for_status()
            result = response.json()
            
            # Extrai a resposta
            bot_response = result.get("response", "").strip()
            
            # Adiciona a resposta ao histórico
            self.chat_history.append({"role": "assistant", "content": bot_response})
            
            return bot_response
            
        except requests.exceptions.HTTPError as e:
            if "404" in str(e):
                return f"❌ Erro 404: Modelo '{self.model}' não encontrado.\n\n💡 Solução:\n1. Baixe o modelo: ollama pull {self.model}\n2. Ou liste modelos disponíveis: ollama list"
            return f"❌ Erro HTTP: {str(e)}"
        except requests.exceptions.ConnectionError:
            return "❌ Erro de conexão: Não foi possível conectar ao Ollama."
        except requests.exceptions.Timeout:
            return "⏱️ Timeout: O modelo demorou muito para responder. Tente novamente."
        except requests.exceptions.RequestException as e:
            return f"❌ Erro na requisição: {str(e)}"
    
    def _build_context(self, current_prompt: str) -> str:
        """
        Constrói o contexto completo com histórico de conversa
        
        Args:
            current_prompt: Prompt atual do usuário
            
        Returns:
            Prompt completo com contexto
        """
        context = f"{self.system_prompt}\n\n"
        
        # Adiciona histórico recente (exceto a última mensagem que já é o prompt atual)
        for msg in self.chat_history[:-1]:
            if msg["role"] == "user":
                context += f"Usuário: {msg['content']}\n"
            else:
                context += f"Assistente: {msg['content']}\n"
        
        context += f"Usuário: {current_prompt}\nAssistente:"
        
        return context
    
    def clear_history(self):
        """Limpa o histórico de conversas"""
        self.chat_history = []
    
    def change_model(self, model_name: str):
        """
        Altera o modelo sendo usado
        
        Args:
            model_name: Nome do modelo (ex: "llama2", "mixtral", "mistral")
        """
        self.model = model_name
        self.clear_history()


if __name__ == "__main__":
    # Teste do módulo
    print("Testando módulo Local LLM...")
    llm = LocalLLM()
    
    if llm.check_connection():
        print("✅ Ollama conectado com sucesso!")
        
        # Teste de conversação
        test_prompt = "Olá, quem é você?"
        print(f"\n👤 Usuário: {test_prompt}")
        
        response = llm.get_response(test_prompt)
        print(f"🤖 Assistente: {response}")
    else:
        print("❌ Ollama não está rodando. Inicie o Ollama e tente novamente.")
