import tkinter as tk
from multiprocessing import Process
import multiprocessing
from tkinter import messagebox
from logica import iniciar

multiprocessing.set_start_method("spawn", force=True)


proceso = None

def iniciar_simulacion():
    global proceso
    if not proceso or not proceso.is_alive():
        proceso = Process(target=iniciar)
        proceso.start()

def detener_simulacion():
    global proceso
    if proceso and proceso.is_alive():
        proceso.terminate()
        proceso.join()
        messagebox.showinfo("Simulación detenida", "La simulación se ha cerrado correctamente.")
        ventana.destroy()

ventana = tk.Tk()
ventana.title("Central Nuclear - Simulación")

boton_inicio = tk.Button(ventana, text="Iniciar Simulación", command=iniciar_simulacion)
boton_inicio.pack(pady=10)

boton_detener = tk.Button(ventana, text="Detener Simulación", command=detener_simulacion)
boton_detener.pack(pady=10)

ventana.protocol("WM_DELETE_WINDOW", lambda: [detener_simulacion(), ventana.destroy()])
ventana.mainloop()
