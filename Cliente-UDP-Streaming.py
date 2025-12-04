import socket
import threading
import time
import tkinter as tk
from tkinter import scrolledtext
from tkinter import messagebox

# Configuración
HOST = "127.0.0.1"   # IP del servidor (cambiar si no está en la misma máquina)
PORT = 6000          # Puerto del servidor
INTERVAL = 0.25      # Intervalo de envío de paquetes (0.25 segundos)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # SOCK_DGRAM = UDP
enviando = False
paquete_contador = 0

def toggle_streaming():
    """Inicia o detiene la transmisión de paquetes."""
    global enviando
    if not enviando:
        enviando = True
        btn_toggle.config(text="Detener Streaming", fg="red")
        threading.Thread(target=iniciar_streaming, daemon=True).start()
    else:
        enviando = False
        btn_toggle.config(text="Iniciar Streaming", fg="green")
        chat_area.insert(tk.END, "\n--- Streaming Detenido ---\n\n")

def iniciar_streaming():
    """Envía paquetes de audio al servidor continuamente."""
    global paquete_contador
    chat_area.insert(tk.END, f"\n--- Streaming Iniciado a {HOST}:{PORT} ---\n")
    
    while enviando:
        paquete_contador += 1
        msg = str(paquete_contador) # El "paquete de audio" es un simple contador
        
        try:
            sock.sendto(msg.encode(), (HOST, PORT))
            chat_area.insert(tk.END, f"⬆️ Enviado Paquete #{msg}\n")
            chat_area.see(tk.END)
            
        except Exception as e:
            chat_area.insert(tk.END, f"❌ Error de envío (paquete perdido): {e}\n")
            # Si hay un error, el streaming debe continuar (propio de UDP)
        
        time.sleep(INTERVAL) # Espera un breve intervalo antes de enviar el siguiente

# --- Interfaz ---
ventana = tk.Tk()
ventana.title("Cliente de Streaming UDP - VoIP")
ventana.geometry("420x400")
ventana.resizable(False, False)

frame = tk.Frame(ventana, padx=10, pady=10)
frame.pack(fill=tk.BOTH, expand=True)

status_label = tk.Label(frame, text=f"📡 Servidor: {HOST}:{PORT}", fg="blue")
status_label.pack(pady=5)

chat_area = scrolledtext.ScrolledText(frame, wrap=tk.WORD, height=15)
chat_area.pack(fill=tk.BOTH, expand=True)

btn_toggle = tk.Button(frame, text="Iniciar Streaming", width=20, fg="green", command=toggle_streaming)
btn_toggle.pack(pady=10)

ventana.mainloop()