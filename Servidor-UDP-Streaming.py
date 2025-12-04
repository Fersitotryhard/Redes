import socket
import threading
import tkinter as tk
from tkinter import scrolledtext

# Configuración
HOST = "0.0.0.0"   # Escucha cualquier IP
PORT = 6000        # Puerto estándar para la comunicación UDP

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) # SOCK_DGRAM = UDP

def iniciar_servidor():
    """Configura el servidor y comienza a escuchar en un hilo separado."""
    try:
        sock.bind((HOST, PORT))
        status_label.config(text=f"🟢 Servidor de Streaming UDP iniciado en {HOST}:{PORT}", fg="green")
        chat_area.insert(tk.END, f"Servidor esperando paquetes de audio...\n")
        btn_iniciar.config(state=tk.DISABLED)

        # Inicia el hilo de escucha para no bloquear la GUI
        threading.Thread(target=escuchar_udp, daemon=True).start()
    except Exception as e:
        chat_area.insert(tk.END, f"❌ Error al iniciar servidor: {e}\n")

def escuchar_udp():
    """Bucle infinito para recibir datagramas."""
    while True:
        try:
            data, addr = sock.recvfrom(1024)
            # Imprime el paquete de audio recibido.
            chat_area.insert(tk.END, f"🎧 Recibido de {addr}: Paquete #{data.decode()}\n")
            chat_area.see(tk.END)
        except:
            # Si el socket se cierra, sal del bucle
            break

# --- Interfaz (Mantiene el mismo diseño simple de tkinter) ---
ventana = tk.Tk()
ventana.title("Servidor de Streaming UDP - VoIP")
ventana.geometry("420x320")
ventana.resizable(False, False)

frame = tk.Frame(ventana, padx=10, pady=10)
frame.pack(fill=tk.BOTH, expand=True)

chat_area = scrolledtext.ScrolledText(frame, wrap=tk.WORD, height=12)
chat_area.pack(fill=tk.BOTH, expand=True)

status_label = tk.Label(frame, text="🔴 Servidor detenido", fg="red")
status_label.pack(pady=5)

btn_iniciar = tk.Button(frame, text="Iniciar Streaming Server",
                        command=lambda: threading.Thread(target=iniciar_servidor, daemon=True).start())
btn_iniciar.pack(pady=5)

ventana.mainloop()