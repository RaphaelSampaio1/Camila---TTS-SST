
"""
Arquivo de Configuração do Chatbot Offline
Contém todas as configurações do sistema
"""

# Configurações do Ollama (LLM Local)
OLLAMA_CONFIG = {
    "url": "http://localhost:11434/api/generate",
    "model": "llama2",  # Pode ser alterado para "mixtral", "mistral", etc.
    "stream": False,
    "temperature": 0.7,  # Controla criatividade (0.0 = conservador, 1.0 = criativo)
}

# Configurações do Whisper (Speech-to-Text)
WHISPER_CONFIG = {
    "model_size": "small",  # MELHORADO: "small" tem MUITO melhor precisão em PT-BR que "base"
    "device": "cpu",  # Use "cuda" se tiver GPU NVIDIA
    "compute_type": "int8",  # "int8" para CPU, "float16" para GPU
    "language": "pt",  # Idioma principal (pt = português)
    
    # ===== MELHORIAS PARA PORTUGUÊS-BR =====
    "task": "transcribe",  # Força transcrição (não tradução)
    "beam_size": 5,  # Aumentado para melhor precisão (padrão é 5, mas explicitado)
    "best_of": 5,  # Considera 5 melhores candidatos
    "patience": 1.0,  # Aguarda por melhores resultados
    "length_penalty": 1.0,  # Penalidade para respostas muito curtas/longas
    "temperature": [0.0, 0.2, 0.4, 0.6, 0.8, 1.0],  # Tenta múltiplas temperaturas se falhar
    "compression_ratio_threshold": 2.4,  # Threshold para detectar falhas
    "log_prob_threshold": -1.0,  # Threshold de probabilidade
    "no_speech_threshold": 0.6,  # Menos sensível para "sem fala" (captura mais)
    "condition_on_previous_text": True,  # Usa contexto anterior
    "initial_prompt": "Olá, como vai? Tudo bem?",  # Prompt inicial em PT-BR ajuda o modelo
    "word_timestamps": False,  # Desativado para velocidade
    "prepend_punctuations": "\"'([{-",
    "append_punctuations": "\"'.。,，!！?？:：)]}、",
    "vad_filter": True,  # NOVO: Filtro de Detecção de Atividade de Voz
    "vad_parameters": {
        "threshold": 0.3,  # Mais sensível (padrão 0.5) - captura voz mais baixa
        "min_speech_duration_ms": 100,  # Mínimo 100ms de fala
        "max_speech_duration_s": 30,  # Máximo 30s de fala contínua
        "min_silence_duration_ms": 1000,  # 1s de silêncio para considerar pausa
        "speech_pad_ms": 200,  # 200ms de padding antes/depois da fala
    }
}

# Configurações de Gravação de Áudio (NOVO)
AUDIO_CONFIG = {
    "sample_rate": 16000,  # Whisper funciona melhor com 16kHz
    "channels": 1,  # Mono
    "dtype": "int16",  # 16-bit
    
    # Detecção de Silêncio Melhorada
    "silence_threshold": 0.015,  # MELHORADO: Mais sensível (era 0.01)
    "silence_duration": 1.5,  # MELHORADO: 1.5s de silêncio para parar (era 2.0)
    "max_recording_duration": 30,  # Máximo 30 segundos
    "chunk_duration": 0.3,  # MELHORADO: Chunks menores = resposta mais rápida (era 0.5)
    
    # Redução de Ruído
    "noise_reduction": True,  # NOVO: Ativa redução de ruído
    "noise_threshold_multiplier": 1.5,  # NOVO: Multiplicador para threshold de ruído
    "calibration_duration": 0.5,  # NOVO: Tempo para calibrar ruído ambiente
    
    # Fallback e Retry
    "max_retries": 2,  # NOVO: Tenta até 2 vezes se falhar
    "retry_message": "🔄 Não entendi bem. Pode repetir?",  # Mensagem amigável
}

# Configurações do pyttsx3 (Text-to-Speech)
TTS_CONFIG = {
    "rate": 150,  # Velocidade da fala (palavras por minuto)
    "volume": 0.9,  # Volume (0.0 a 1.0)
    "voice_index": 0,  # Índice da voz (0 = primeira voz disponível)
}

# Configurações da Interface
GUI_CONFIG = {
    "window_title": "Chatbot Offline - TTS/STT",
    "window_size": "800x600",
    "theme": {
        "bg_color": "#2c3e50",
        "text_color": "#ecf0f1",
        "button_color": "#3498db",
        "button_active": "#2ecc71",
        "button_disabled": "#95a5a6",
    }
}

# Configurações de Chat
CHAT_CONFIG = {
    "max_history": 10,  # Número máximo de mensagens no histórico
    "system_prompt": "Você é um assistente virtual prestativo e amigável. Responda de forma clara e concisa.",
}
