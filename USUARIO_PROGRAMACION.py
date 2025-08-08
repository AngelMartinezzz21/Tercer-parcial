import tkinter as tk

def al_hacer_click():
    print("¡Hiciste clic en el botón!")

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Botón Interactivo")

# Crear botón
boton = tk.Button(ventana, text="Hola cliente pulsa este boton para avanzar", command=al_hacer_click)
boton.pack()

# Ejecutar ventana
ventana.mainloop()
