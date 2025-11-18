
"""
Chatbot Offline com TTS e STT
Aplicação principal que integra todos os módulos
"""

import sys
import os

# Adiciona o diretório modules ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.local_llm import LocalLLM
from modules.text_to_speech import TextToSpeech
from modules.speech_to_text import SpeechToText
from modules.gui import ChatbotGUI


class OfflineChatbot:
    """Classe principal do chatbot offline"""
    
    def __init__(self):
        print("🚀 Inicializando Chatbot Offline...")
        
        # Inicializa os módulos
        self.llm = LocalLLM()
        self.tts = TextToSpeech()
        self.stt = SpeechToText()
        
        # Verifica se todos os módulos foram inicializados
        self.check_initialization()
        
        # Inicializa a GUI
        self.gui = ChatbotGUI(
            on_send_callback=self.handle_text_input,
            on_speak_callback=self.handle_voice_input,
            on_stop_callback=self.handle_stop
        )
        
        # Mensagem de boas-vindas
        welcome_message = "Olá! Sou seu assistente virtual offline. Você pode conversar comigo por texto ou voz!"
        self.gui.add_message("Bot", welcome_message)
        self.tts.speak(welcome_message, blocking=False)
        
        print("✅ Chatbot inicializado com sucesso!")
    
    def check_initialization(self):
        """Verifica se todos os componentes foram inicializados corretamente"""
        issues = []
        
        if not self.llm.check_connection():
            issues.append("⚠️ Ollama não está rodando. Respostas do bot não funcionarão.")
            issues.append("   💡 Solução: Abra o Ollama ou execute 'ollama serve' no terminal")
        else:
            # Verifica se o modelo existe
            if not self.llm.check_model_exists():
                available = self.llm.list_available_models()
                if available:
                    models_str = ", ".join(available)
                    issues.append(f"⚠️ Modelo '{self.llm.model}' não encontrado.")
                    issues.append(f"   📋 Modelos disponíveis: {models_str}")
                    issues.append(f"   💡 Solução: ollama pull {self.llm.model}")
                else:
                    issues.append("⚠️ Nenhum modelo Ollama instalado.")
                    issues.append(f"   💡 Solução: ollama pull llama2")
            else:
                print(f"✅ Modelo Ollama '{self.llm.model}' pronto!")
        
        if not self.stt.model:
            issues.append("⚠️ Modelo Whisper não carregado. Entrada de voz não funcionará.")
        else:
            print(f"✅ Modelo Whisper pronto!")
        
        if not self.tts.engine:
            issues.append("⚠️ Engine TTS não disponível. Saída de voz não funcionará.")
        else:
            print(f"✅ Engine TTS pronta!")
        
        if issues:
            print("\n" + "="*60)
            print("AVISOS DE INICIALIZAÇÃO:")
            for issue in issues:
                print(f"  {issue}")
            print("="*60 + "\n")
    
    def handle_text_input(self, text: str) -> str:
        """
        Processa entrada de texto
        
        Args:
            text: Texto do usuário
            
        Returns:
            Resposta do bot
        """
        try:
            # Obtém resposta do LLM
            response = self.llm.get_response(text)
            
            # Fala a resposta (não-bloqueante)
            if response and not response.startswith("❌"):
                self.tts.speak(response, blocking=False)
            
            return response
            
        except Exception as e:
            error_msg = f"❌ Erro ao processar: {str(e)}"
            print(error_msg)
            return error_msg
    
    def handle_voice_input(self) -> str:
        """
        Processa entrada de voz
        
        Returns:
            Texto transcrito ou mensagem de erro
        """
        try:
            # Grava e transcreve
            text = self.stt.listen_until_silence()
            
            if text and not text.startswith("❌"):
                # Se transcreveu com sucesso, processa com o LLM
                response = self.llm.get_response(text)
                
                # Adiciona resposta ao chat (a GUI já adicionou o texto do usuário)
                self.gui.add_message("Bot", response)
                
                # Fala a resposta
                if response and not response.startswith("❌"):
                    self.tts.speak(response, blocking=False)
            
            return text
            
        except Exception as e:
            error_msg = f"❌ Erro na entrada de voz: {str(e)}"
            print(error_msg)
            return error_msg
    
    def handle_stop(self):
        """Para o processamento atual"""
        self.stt.stop_recording()
        self.tts.stop()
        print("⏹️ Processamento interrompido")
    
    def run(self):
        """Inicia a aplicação"""
        try:
            self.gui.run()
        except KeyboardInterrupt:
            print("\n👋 Encerrando chatbot...")
            sys.exit(0)


def main():
    """Função principal"""
    # Verifica requisitos básicos
    print("="*60)
    print("  CHATBOT OFFLINE - TTS/STT")
    print("="*60)
    print("\n📋 Verificando requisitos...\n")
    
    # Cria e executa o chatbot
    try:
        chatbot = OfflineChatbot()
        chatbot.run()
    except Exception as e:
        print(f"\n❌ Erro fatal: {e}")
        input("\nPressione Enter para sair...")
        sys.exit(1)


if __name__ == "__main__":
    main()
