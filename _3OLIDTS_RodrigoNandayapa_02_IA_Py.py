import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

def aceptar():
    nombre = entrada.get()
    if nombre.strip():
        messagebox.showinfo("Bienvenido", f"Hola, {nombre} 👋")
    else:
        messagebox.showwarning("Error", "Por favor ingresa un nombre")

def cancelar():
    ventana.destroy()  # cierra la ventana

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Práctica 02 Python")
ventana.geometry("520x480")
ventana.resizable(False, False)  # para que no cambie el tamaño

# Frame contenedor (para mejor organización)
frame = ttk.Frame(ventana, padding=20)
frame.pack(expand=True)

# Etiqueta
etiqueta1 = ttk.Label(frame, text="Ingrese su nombre:", font=("Arial", 12))
etiqueta1.grid(row=0, column=0, sticky="w", pady=10)

# Caja de texto
entrada = ttk.Entry(frame, width=30)
entrada.grid(row=1, column=0, pady=10)

# Botones
btnAceptar = ttk.Button(frame, text="Aceptar", command=aceptar)
btnAceptar.grid(row=2, column=0, sticky="w", pady=10)

btnCancelar = ttk.Button(frame, text="Cancelar", command=cancelar)
btnCancelar.grid(row=2, column=0, sticky="e", pady=10)

ventana.mainloop()

