import tkinter as tk
import string
import random

ventana = tk.Tk()
ventana.title("GENERADOR DE CONTRASEÑAS SEGURAS")
ventana.geometry("400x200")
ventana.resizable(False,False)

#variables
letras = tk.BooleanVar()
numeros = tk.BooleanVar()
simbolos = tk.BooleanVar()

#funcion
def generar_contrasena():
    caracteres = ""

    if letras.get():
        caracteres += string.ascii_letters

    if numeros.get():
        caracteres += string.digits

    if simbolos.get():
        caracteres += string.punctuation

    if len(caracteres) == 0:
        txt_contrasena.delete(0, tk.END)
        txt_contrasena.insert(0, "Seleccione al menos una opción")
        return
    contrasena = "".join(random.choice(caracteres) for _ in range(12))

    txt_contrasena.delete(0, tk.END)
    txt_contrasena.insert(0, contrasena)


# ---------- ENTRADA ----------
txt_contrasena = tk.Entry(ventana, width=40, bd=3, font=("Arial", 11))
txt_contrasena.pack(pady=10)

# ---------- FRAME CHECKBOX ----------
label = tk.Label(ventana, text="Elije minimo 2 opciones")
label.config(padx=10, font=("Arial", 10, "bold"))
label.pack()


frame_checks = tk.Frame(ventana)
frame_checks.pack(pady=5)

tk.Checkbutton(frame_checks, text="Letras", variable=letras).grid(row=0, column=0, padx=10)
tk.Checkbutton(frame_checks, text="Números", variable=numeros).grid(row=0, column=1, padx=10)
tk.Checkbutton(frame_checks, text="Símbolos", variable=simbolos).grid(row=0, column=2, padx=10)

# ---------- BOTON ----------
btn_generar = tk.Button(ventana, text="Generar Contraseña", width=25, height=2, command=generar_contrasena)
btn_generar.pack(pady=15)

ventana.mainloop()