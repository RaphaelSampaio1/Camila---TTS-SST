
"""
Módulo de Text-to-Speech (TTS)
Converte texto em fala usando pyttsx3
"""

import pyttsx3
import threading
from typing import Optional
from config import TTS_CONFIG


class TextToSpeech:
    """Classe para gerenciar síntese de voz"""
    
    def __init__(self):
        self.engine = None
        self.is_speaking = False
        self.initialize_engine()
        
    def initialize_engine(self):
        """Inicializa o engine do pyttsx3"""
        try:
            self.engine = pyttsx3.init()
            
            # Configura propriedades
            self.engine.setProperty('rate', TTS_CONFIG["rate"])
            self.engine.setProperty('volume', TTS_CONFIG["volume"])
            
            # Tenta selecionar uma voz em português
            voices = self.engine.getProperty('voices')
            
            # Procura por voz em português
            pt_voice = None
            for voice in voices:
                if 'portuguese' in voice.name.lower() or 'brasil' in voice.name.lower():
                    pt_voice = voice.id
                    break
            
            if pt_voice:
                self.engine.setProperty('voice', pt_voice)
            elif len(voices) > TTS_CONFIG["voice_index"]:
                self.engine.setProperty('voice', voices[TTS_CONFIG["voice_index"]].id)
                
            print("✅ TTS inicializado com sucesso!")
            
        except Exception as e:
            print(f"❌ Erro ao inicializar TTS: {e}")
            self.engine = None
    
    def speak(self, text: str, blocking: bool = False):
        """
        Converte texto em fala
        
        Args:
            text: Texto a ser falado
            blocking: Se True, bloqueia até terminar de falar
        """
        if not self.engine:
            print("❌ Engine TTS não está disponível")
            return
        
        if not text or text.strip() == "":
            return
        
        # Remove caracteres especiais que podem causar problemas
        text = self._clean_text(text)
        
        if blocking:
            # Modo bloqueante (espera terminar)
            self.is_speaking = True
            self.engine.say(text)
            self.engine.runAndWait()
            self.is_speaking = False
        else:
            # Modo não-bloqueante (executa em thread separada)
            thread = threading.Thread(target=self._speak_thread, args=(text,))
            thread.daemon = True
            thread.start()
    
    def _speak_thread(self, text: str):
        """Thread para falar de forma não-bloqueante"""
        self.is_speaking = True
        self.engine.say(text)
        self.engine.runAndWait()
        self.is_speaking = False
    
    def _clean_text(self, text: str) -> str:
        """
        Limpa o texto removendo caracteres problemáticos
        
        Args:
            text: Texto original
            
        Returns:
            Texto limpo
        """
        # Remove emojis e símbolos especiais
        text = text.replace("❌", "Erro:")
        text = text.replace("✅", "")
        text = text.replace("⏱️", "")
        text = text.replace("🤖", "")
        text = text.replace("👤", "")
        
        return text.strip()
    
    def stop(self):
        """Para a fala atual"""
        if self.engine and self.is_speaking:
            self.engine.stop()
            self.is_speaking = False
    
    def get_available_voices(self) -> list:
        """
        Retorna lista de vozes disponíveis
        
        Returns:
            Lista com informações das vozes
        """
        if not self.engine:
            return []
        
        voices = self.engine.getProperty('voices')
        voice_list = []
        
        for i, voice in enumerate(voices):
            voice_list.append({
                "index": i,
                "name": voice.name,
                "id": voice.id,
                "languages": voice.languages
            })
        
        return voice_list
    
    def set_voice(self, voice_index: int):
        """
        Define a voz a ser usada
        
        Args:
            voice_index: Índice da voz na lista de vozes disponíveis
        """
        if not self.engine:
            return
        
        voices = self.engine.getProperty('voices')
        if 0 <= voice_index < len(voices):
            self.engine.setProperty('voice', voices[voice_index].id)
    
    def set_rate(self, rate: int):
        """
        Define a velocidade da fala
        
        Args:
            rate: Palavras por minuto (geralmente entre 100 e 200)
        """
        if self.engine:
            self.engine.setProperty('rate', rate)
    
    def set_volume(self, volume: float):
        """
        Define o volume da fala
        
        Args:
            volume: Volume entre 0.0 e 1.0
        """
        if self.engine:
            volume = max(0.0, min(1.0, volume))
            self.engine.setProperty('volume', volume)


if __name__ == "__main__":
    # Teste do módulo
    print("Testando módulo Text-to-Speech...")
    
    tts = TextToSpeech()
    
    print("\nVozes disponíveis:")
    for voice in tts.get_available_voices():
        print(f"  [{voice['index']}] {voice['name']}")
    
    print("\nTestando fala...")
    tts.speak("Olá! Este é um teste do sistema de síntese de voz.", blocking=True)
    print("✅ Teste concluído!")
