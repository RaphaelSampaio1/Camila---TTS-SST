
"""
Módulo de Interface Gráfica (GUI)
Interface Tkinter para o chatbot
"""

import tkinter as tk
from tkinter import scrolledtext, messagebox
import threading
from typing import Callable
from config import GUI_CONFIG


class ChatbotGUI:
    """Classe para gerenciar a interface gráfica"""
    
    def __init__(self, 
                 on_send_callback: Callable[[str], str],
                 on_speak_callback: Callable[[], str],
                 on_stop_callback: Callable[[], None]):
        """
        Inicializa a GUI
        
        Args:
            on_send_callback: Função chamada ao enviar texto
            on_speak_callback: Função chamada ao clicar em "Falar"
            on_stop_callback: Função chamada ao parar
        """
        self.on_send_callback = on_send_callback
        self.on_speak_callback = on_speak_callback
        self.on_stop_callback = on_stop_callback
        
        self.root = tk.Tk()
        self.root.title(GUI_CONFIG["window_title"])
        self.root.geometry(GUI_CONFIG["window_size"])
        self.root.configure(bg=GUI_CONFIG["theme"]["bg_color"])
        
        self.is_processing = False
        self.setup_ui()
    
    def setup_ui(self):
        """Configura todos os elementos da interface"""
        theme = GUI_CONFIG["theme"]
        
        # Área de chat (histórico)
        chat_frame = tk.Frame(self.root, bg=theme["bg_color"])
        chat_frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        
        tk.Label(
            chat_frame,
            text="💬 Conversa",
            bg=theme["bg_color"],
            fg=theme["text_color"],
            font=("Arial", 12, "bold")
        ).pack(anchor=tk.W)
        
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            width=80,
            height=20,
            font=("Arial", 10),
            bg="#34495e",
            fg=theme["text_color"],
            state=tk.DISABLED
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        
        # Área de input de texto
        input_frame = tk.Frame(self.root, bg=theme["bg_color"])
        input_frame.pack(pady=5, padx=10, fill=tk.X)
        
        tk.Label(
            input_frame,
            text="✍️ Sua mensagem:",
            bg=theme["bg_color"],
            fg=theme["text_color"],
            font=("Arial", 10)
        ).pack(anchor=tk.W)
        
        # Frame para input e botão enviar
        entry_frame = tk.Frame(input_frame, bg=theme["bg_color"])
        entry_frame.pack(fill=tk.X, pady=5)
        
        self.text_input = tk.Entry(
            entry_frame,
            font=("Arial", 11),
            bg="#34495e",
            fg=theme["text_color"],
            insertbackground=theme["text_color"]
        )
        self.text_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.text_input.bind("<Return>", lambda e: self.send_text_message())
        
        self.send_button = tk.Button(
            entry_frame,
            text="📤 Enviar",
            command=self.send_text_message,
            bg=theme["button_color"],
            fg="white",
            font=("Arial", 10, "bold"),
            width=10
        )
        self.send_button.pack(side=tk.RIGHT)
        
        # Área de controles de voz
        voice_frame = tk.Frame(self.root, bg=theme["bg_color"])
        voice_frame.pack(pady=10, padx=10, fill=tk.X)
        
        tk.Label(
            voice_frame,
            text="🎤 Controles de Voz",
            bg=theme["bg_color"],
            fg=theme["text_color"],
            font=("Arial", 12, "bold")
        ).pack(anchor=tk.W)
        
        # Frame para botões de voz
        voice_buttons_frame = tk.Frame(voice_frame, bg=theme["bg_color"])
        voice_buttons_frame.pack(pady=5)
        
        self.speak_button = tk.Button(
            voice_buttons_frame,
            text="🎤 Falar",
            command=self.start_voice_input,
            bg=theme["button_color"],
            fg="white",
            font=("Arial", 12, "bold"),
            width=15,
            height=2
        )
        self.speak_button.pack(side=tk.LEFT, padx=5)
        
        self.stop_button = tk.Button(
            voice_buttons_frame,
            text="⏹️ Parar",
            command=self.stop_processing,
            bg=theme["button_disabled"],
            fg="white",
            font=("Arial", 12, "bold"),
            width=15,
            height=2,
            state=tk.DISABLED
        )
        self.stop_button.pack(side=tk.LEFT, padx=5)
        
        # Label de status
        self.status_label = tk.Label(
            voice_frame,
            text="💤 Aguardando...",
            bg=theme["bg_color"],
            fg=theme["text_color"],
            font=("Arial", 10, "italic")
        )
        self.status_label.pack(pady=5)
        
        # Botão de limpar conversa
        clear_button = tk.Button(
            self.root,
            text="🗑️ Limpar Conversa",
            command=self.clear_chat,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 10)
        )
        clear_button.pack(pady=5)
    
    def add_message(self, sender: str, message: str):
        """
        Adiciona mensagem ao chat
        
        Args:
            sender: "Você" ou "Bot"
            message: Conteúdo da mensagem
        """
        self.chat_display.config(state=tk.NORMAL)
        
        if sender == "Você":
            self.chat_display.insert(tk.END, f"\n👤 Você: ", "user")
            self.chat_display.tag_config("user", foreground="#3498db", font=("Arial", 10, "bold"))
        else:
            self.chat_display.insert(tk.END, f"\n🤖 Bot: ", "bot")
            self.chat_display.tag_config("bot", foreground="#2ecc71", font=("Arial", 10, "bold"))
        
        self.chat_display.insert(tk.END, f"{message}\n")
        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)
    
    def send_text_message(self):
        """Envia mensagem de texto"""
        message = self.text_input.get().strip()
        
        if not message:
            return
        
        if self.is_processing:
            messagebox.showwarning("Aguarde", "O bot está processando. Aguarde um momento.")
            return
        
        # Limpa input
        self.text_input.delete(0, tk.END)
        
        # Adiciona mensagem do usuário
        self.add_message("Você", message)
        
        # Processa em thread separada
        thread = threading.Thread(target=self._process_text_message, args=(message,))
        thread.daemon = True
        thread.start()
    
    def _process_text_message(self, message: str):
        """Processa mensagem de texto em background"""
        self.set_processing(True, "🔄 Pensando...")
        
        # Chama callback
        response = self.on_send_callback(message)
        
        # Adiciona resposta do bot
        self.root.after(0, lambda: self.add_message("Bot", response))
        
        self.set_processing(False, "💤 Aguardando...")
    
    def start_voice_input(self):
        """Inicia entrada por voz"""
        if self.is_processing:
            messagebox.showwarning("Aguarde", "O bot está processando. Aguarde um momento.")
            return
        
        # Processa em thread separada
        thread = threading.Thread(target=self._process_voice_input)
        thread.daemon = True
        thread.start()
    
    def _process_voice_input(self):
        """Processa entrada de voz em background"""
        self.set_processing(True, "🎤 Ouvindo... Fale agora!")
        
        # Chama callback de voz
        result = self.on_speak_callback()
        
        if result and not result.startswith("❌"):
            # Adiciona o que o usuário disse
            self.root.after(0, lambda: self.add_message("Você", result))
        else:
            # Mostra erro
            self.root.after(0, lambda: self.update_status(result))
        
        self.set_processing(False, "💤 Aguardando...")
    
    def stop_processing(self):
        """Para o processamento atual"""
        self.on_stop_callback()
        self.set_processing(False, "⏹️ Parado")
    
    def set_processing(self, is_processing: bool, status: str):
        """
        Define estado de processamento
        
        Args:
            is_processing: Se está processando
            status: Mensagem de status
        """
        self.is_processing = is_processing
        
        def update():
            if is_processing:
                self.speak_button.config(state=tk.DISABLED, bg=GUI_CONFIG["theme"]["button_disabled"])
                self.stop_button.config(state=tk.NORMAL, bg="#e74c3c")
                self.send_button.config(state=tk.DISABLED)
            else:
                self.speak_button.config(state=tk.NORMAL, bg=GUI_CONFIG["theme"]["button_color"])
                self.stop_button.config(state=tk.DISABLED, bg=GUI_CONFIG["theme"]["button_disabled"])
                self.send_button.config(state=tk.NORMAL)
            
            self.status_label.config(text=status)
        
        self.root.after(0, update)
    
    def update_status(self, status: str):
        """Atualiza a mensagem de status"""
        self.status_label.config(text=status)
    
    def clear_chat(self):
        """Limpa o histórico de chat"""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete(1.0, tk.END)
        self.chat_display.config(state=tk.DISABLED)
    
    def run(self):
        """Inicia o loop da interface"""
        self.root.mainloop()
    
    def show_error(self, title: str, message: str):
        """Mostra mensagem de erro"""
        messagebox.showerror(title, message)
    
    def show_info(self, title: str, message: str):
        """Mostra mensagem informativa"""
        messagebox.showinfo(title, message)


if __name__ == "__main__":
    # Teste da GUI
    def mock_send(text):
        return f"Você disse: {text}"
    
    def mock_speak():
        return "Teste de fala"
    
    def mock_stop():
        print("Parado")
    
    gui = ChatbotGUI(mock_send, mock_speak, mock_stop)
    gui.add_message("Bot", "Olá! Sou seu assistente virtual. Como posso ajudar?")
    gui.run()
