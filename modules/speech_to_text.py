
"""
Módulo de Speech-to-Text (STT) - VERSÃO MELHORADA
Converte fala em texto usando faster-whisper com melhorias para português-BR
"""

import sounddevice as sd
import numpy as np
import wave
import tempfile
import os
from faster_whisper import WhisperModel
from config import WHISPER_CONFIG, AUDIO_CONFIG


class SpeechToText:
    """Classe para gerenciar reconhecimento de fala - OTIMIZADA PARA PT-BR"""
    
    def __init__(self):
        self.model = None
        self.is_recording = False
        self.sample_rate = AUDIO_CONFIG["sample_rate"]
        self.noise_level = None  # Para calibração de ruído ambiente
        self.previous_text = ""  # Para contexto
        self.initialize_model()
    
    def initialize_model(self):
        """Inicializa o modelo Whisper com configurações otimizadas"""
        try:
            print(f"🔄 Carregando modelo Whisper ({WHISPER_CONFIG['model_size']})...")
            print(f"   ℹ️ Modelo '{WHISPER_CONFIG['model_size']}' oferece MUITO melhor precisão em PT-BR!")
            
            self.model = WhisperModel(
                WHISPER_CONFIG["model_size"],
                device=WHISPER_CONFIG["device"],
                compute_type=WHISPER_CONFIG["compute_type"]
            )
            
            print("✅ Modelo Whisper carregado com sucesso!")
            print("   🇧🇷 Otimizado para Português do Brasil")
            
        except Exception as e:
            print(f"❌ Erro ao carregar modelo Whisper: {e}")
            print(f"   💡 Tente: pip install --upgrade faster-whisper")
            self.model = None
    
    def calibrate_noise(self, duration: float = None):
        """
        Calibra o nível de ruído ambiente para melhor detecção
        
        Args:
            duration: Duração da calibração em segundos
        """
        if duration is None:
            duration = AUDIO_CONFIG["calibration_duration"]
        
        try:
            print(f"🔇 Calibrando ruído ambiente... (fique em silêncio por {duration}s)")
            
            # Grava silêncio ambiente
            audio_data = sd.rec(
                int(duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=AUDIO_CONFIG["channels"],
                dtype=AUDIO_CONFIG["dtype"]
            )
            sd.wait()
            
            # Calcula nível médio de ruído
            amplitude = np.abs(audio_data).mean() / 32768.0
            self.noise_level = amplitude * AUDIO_CONFIG["noise_threshold_multiplier"]
            
            print(f"✅ Calibração concluída! Nível de ruído: {self.noise_level:.4f}")
            
        except Exception as e:
            print(f"⚠️ Falha na calibração de ruído: {e}")
            self.noise_level = AUDIO_CONFIG["silence_threshold"]
    
    def record_audio(self, duration: int = 5) -> str:
        """
        Grava áudio do microfone por um tempo determinado
        
        Args:
            duration: Duração da gravação em segundos
            
        Returns:
            Caminho do arquivo de áudio temporário
        """
        print(f"🎤 Gravando por {duration} segundos...")
        self.is_recording = True
        
        try:
            # Grava áudio
            audio_data = sd.rec(
                int(duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=AUDIO_CONFIG["channels"],
                dtype=AUDIO_CONFIG["dtype"]
            )
            sd.wait()  # Aguarda conclusão da gravação
            
            self.is_recording = False
            
            # Aplica redução de ruído se habilitado
            if AUDIO_CONFIG["noise_reduction"] and self.noise_level:
                audio_data = self._reduce_noise(audio_data)
            
            # Salva em arquivo temporário
            temp_filename = self._save_audio_to_temp(audio_data)
            
            print("✅ Gravação concluída!")
            return temp_filename
            
        except Exception as e:
            print(f"❌ Erro durante gravação: {e}")
            self.is_recording = False
            return None
    
    def record_audio_until_silence(self, 
                                   max_duration: int = None, 
                                   silence_threshold: float = None, 
                                   silence_duration: float = None) -> str:
        """
        Grava áudio até detectar silêncio - VERSÃO MELHORADA
        
        Args:
            max_duration: Duração máxima em segundos
            silence_threshold: Limiar de amplitude para considerar silêncio
            silence_duration: Duração de silêncio para parar (segundos)
            
        Returns:
            Caminho do arquivo de áudio temporário
        """
        # Usa configurações padrão se não especificadas
        if max_duration is None:
            max_duration = AUDIO_CONFIG["max_recording_duration"]
        if silence_threshold is None:
            silence_threshold = self.noise_level if self.noise_level else AUDIO_CONFIG["silence_threshold"]
        if silence_duration is None:
            silence_duration = AUDIO_CONFIG["silence_duration"]
        
        print("🎤 Gravando... (fale agora)")
        print(f"   ℹ️ Threshold de silêncio: {silence_threshold:.4f}")
        self.is_recording = True
        
        chunk_duration = AUDIO_CONFIG["chunk_duration"]
        chunks = []
        silent_chunks = 0
        speech_detected = False  # Flag para saber se detectou fala
        max_chunks = int(max_duration / chunk_duration)
        silence_chunks_needed = int(silence_duration / chunk_duration)
        
        try:
            for i in range(max_chunks):
                if not self.is_recording:
                    break
                
                # Grava um chunk
                chunk = sd.rec(
                    int(chunk_duration * self.sample_rate),
                    samplerate=self.sample_rate,
                    channels=AUDIO_CONFIG["channels"],
                    dtype=AUDIO_CONFIG["dtype"]
                )
                sd.wait()
                
                # Verifica se é silêncio ou fala
                amplitude = np.abs(chunk).mean() / 32768.0  # Normaliza para 0-1
                
                # Mostra indicador visual de volume
                bars = int(amplitude * 50)  # Escala para 50 caracteres
                if i % 3 == 0:  # Atualiza a cada 3 chunks para não poluir
                    print(f"   🔊 {'█' * bars}{'░' * (50-bars)} {amplitude:.3f}", end='\r')
                
                if amplitude < silence_threshold:
                    # É silêncio
                    silent_chunks += 1
                    
                    # Só para se já tiver detectado fala antes
                    if speech_detected and silent_chunks >= silence_chunks_needed:
                        print("\n🔇 Silêncio detectado, finalizando...")
                        break
                else:
                    # É fala
                    speech_detected = True
                    silent_chunks = 0
                
                chunks.append(chunk)
            
            print()  # Nova linha após os indicadores visuais
            self.is_recording = False
            
            if not chunks:
                print("⚠️ Nenhum áudio gravado")
                return None
            
            if not speech_detected:
                print("⚠️ Nenhuma fala detectada no áudio")
                # Ainda tenta processar, pode ter sido fala muito baixa
            
            # Combina todos os chunks
            audio_data = np.concatenate(chunks)
            
            # Aplica redução de ruído se habilitado
            if AUDIO_CONFIG["noise_reduction"] and self.noise_level:
                audio_data = self._reduce_noise(audio_data)
            
            # Salva em arquivo temporário
            temp_filename = self._save_audio_to_temp(audio_data)
            
            print("✅ Gravação concluída!")
            return temp_filename
            
        except Exception as e:
            print(f"❌ Erro durante gravação: {e}")
            self.is_recording = False
            return None
    
    def _reduce_noise(self, audio_data: np.ndarray) -> np.ndarray:
        """
        Aplica redução básica de ruído no áudio
        
        Args:
            audio_data: Array numpy com dados de áudio
            
        Returns:
            Array numpy com áudio processado
        """
        try:
            # Método simples: subtrai o nível de ruído calibrado
            # Converte para float para operações
            audio_float = audio_data.astype(np.float32)
            
            # Subtrai ruído
            noise_level_int16 = self.noise_level * 32768.0
            audio_float = np.where(
                np.abs(audio_float) > noise_level_int16,
                audio_float,
                0
            )
            
            # Volta para int16
            return audio_float.astype(np.int16)
            
        except Exception as e:
            print(f"⚠️ Falha na redução de ruído: {e}")
            return audio_data
    
    def _save_audio_to_temp(self, audio_data: np.ndarray) -> str:
        """
        Salva dados de áudio em arquivo temporário WAV
        
        Args:
            audio_data: Array numpy com dados de áudio
            
        Returns:
            Caminho do arquivo temporário
        """
        try:
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.wav')
            temp_filename = temp_file.name
            temp_file.close()
            
            # Escreve arquivo WAV
            with wave.open(temp_filename, 'wb') as wf:
                wf.setnchannels(AUDIO_CONFIG["channels"])
                wf.setsampwidth(2)  # 16-bit
                wf.setframerate(self.sample_rate)
                wf.writeframes(audio_data.tobytes())
            
            return temp_filename
            
        except Exception as e:
            print(f"❌ Erro ao salvar áudio: {e}")
            return None
    
    def transcribe(self, audio_file: str, retry_count: int = 0) -> str:
        """
        Transcreve arquivo de áudio para texto - VERSÃO MELHORADA
        
        Args:
            audio_file: Caminho do arquivo de áudio
            retry_count: Contador interno de tentativas
            
        Returns:
            Texto transcrito
        """
        if not self.model:
            return "❌ Modelo Whisper não está carregado"
        
        if not audio_file or not os.path.exists(audio_file):
            return "❌ Arquivo de áudio inválido"
        
        try:
            print("🔄 Transcrevendo áudio...")
            
            # Prepara parâmetros de transcrição com todas as melhorias
            transcribe_params = {
                "audio": audio_file,
                "language": WHISPER_CONFIG["language"],
                "task": WHISPER_CONFIG.get("task", "transcribe"),
                "beam_size": WHISPER_CONFIG.get("beam_size", 5),
                "best_of": WHISPER_CONFIG.get("best_of", 5),
                "patience": WHISPER_CONFIG.get("patience", 1.0),
                "length_penalty": WHISPER_CONFIG.get("length_penalty", 1.0),
                "temperature": WHISPER_CONFIG.get("temperature", [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]),
                "compression_ratio_threshold": WHISPER_CONFIG.get("compression_ratio_threshold", 2.4),
                "log_prob_threshold": WHISPER_CONFIG.get("log_prob_threshold", -1.0),
                "no_speech_threshold": WHISPER_CONFIG.get("no_speech_threshold", 0.6),
                "condition_on_previous_text": WHISPER_CONFIG.get("condition_on_previous_text", True),
                "word_timestamps": WHISPER_CONFIG.get("word_timestamps", False),
                "prepend_punctuations": WHISPER_CONFIG.get("prepend_punctuations", "\"'([{-"),
                "append_punctuations": WHISPER_CONFIG.get("append_punctuations", "\"'.。,，!！?？:：)]}、"),
            }
            
            # Adiciona prompt inicial em PT-BR (ajuda MUITO o modelo)
            if WHISPER_CONFIG.get("initial_prompt"):
                transcribe_params["initial_prompt"] = WHISPER_CONFIG["initial_prompt"]
                # Se temos contexto anterior, adiciona ao prompt
                if self.previous_text:
                    transcribe_params["initial_prompt"] += " " + self.previous_text[-200:]  # Últimos 200 chars
            
            # Adiciona VAD se configurado
            if WHISPER_CONFIG.get("vad_filter", False):
                transcribe_params["vad_filter"] = True
                if WHISPER_CONFIG.get("vad_parameters"):
                    transcribe_params["vad_parameters"] = WHISPER_CONFIG["vad_parameters"]
            
            # Transcreve com todos os parâmetros otimizados
            segments, info = self.model.transcribe(**transcribe_params)
            
            # Combina todos os segmentos
            text_segments = [segment.text.strip() for segment in segments]
            text = " ".join(text_segments).strip()
            
            # Remove arquivo temporário
            try:
                os.remove(audio_file)
            except:
                pass
            
            if text:
                print(f"✅ Transcrição: {text}")
                # Guarda para contexto futuro
                self.previous_text = text
                return text
            else:
                # Nenhum texto detectado
                if retry_count < AUDIO_CONFIG["max_retries"]:
                    print(f"⚠️ Nenhuma fala detectada. Tentativa {retry_count + 1}/{AUDIO_CONFIG['max_retries']}")
                    return "❌ Nenhuma fala detectada"
                else:
                    return "❌ Nenhuma fala detectada"
            
        except Exception as e:
            print(f"❌ Erro na transcrição: {e}")
            
            # Tenta retry se configurado
            if retry_count < AUDIO_CONFIG["max_retries"]:
                print(f"🔄 Tentando novamente... ({retry_count + 1}/{AUDIO_CONFIG['max_retries']})")
                return self.transcribe(audio_file, retry_count + 1)
            
            return f"❌ Erro na transcrição após {AUDIO_CONFIG['max_retries']} tentativas"
    
    def listen(self, duration: int = 5) -> str:
        """
        Grava e transcreve de uma vez
        
        Args:
            duration: Duração da gravação em segundos
            
        Returns:
            Texto transcrito
        """
        audio_file = self.record_audio(duration)
        if audio_file:
            return self.transcribe(audio_file)
        return "❌ Falha na gravação"
    
    def listen_until_silence(self) -> str:
        """
        Grava até detectar silêncio e transcreve - VERSÃO MELHORADA
        
        Returns:
            Texto transcrito
        """
        # Calibra ruído ambiente se ainda não foi feito
        if self.noise_level is None and AUDIO_CONFIG["noise_reduction"]:
            self.calibrate_noise()
        
        audio_file = self.record_audio_until_silence()
        if audio_file:
            return self.transcribe(audio_file)
        return "❌ Falha na gravação"
    
    def stop_recording(self):
        """Para a gravação atual"""
        self.is_recording = False
        print("⏹️ Gravação interrompida")
    
    def reset_context(self):
        """Reseta o contexto de conversação"""
        self.previous_text = ""
        print("🔄 Contexto de voz resetado")


if __name__ == "__main__":
    # Teste do módulo
    print("="*60)
    print("  TESTE DO MÓDULO SPEECH-TO-TEXT MELHORADO")
    print("="*60)
    
    stt = SpeechToText()
    
    if stt.model:
        print("\n✅ Modelo carregado com sucesso!")
        print("\n📋 Melhorias aplicadas:")
        print("   ✓ Modelo 'small' (melhor precisão PT-BR)")
        print("   ✓ Detecção de atividade de voz (VAD)")
        print("   ✓ Redução de ruído ambiente")
        print("   ✓ Retry automático")
        print("   ✓ Threshold de silêncio otimizado")
        print("   ✓ Contexto de conversação")
        
        print("\n⚠️ Atenção: Fale após o sinal!")
        input("Pressione Enter para começar o teste de gravação...")
        
        text = stt.listen_until_silence()
        print(f"\n📝 Resultado final: {text}")
    else:
        print("❌ Não foi possível inicializar o modelo")
