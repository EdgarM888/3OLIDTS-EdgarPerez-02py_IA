import tkinter as tk
from tkinter import ttk, messagebox


class PracticaApp(tk.Tk):
    def __init__(self):
        super().__init__()

        # Configuracion de la ventana principal
        self.title("Practica 02 Python")
        self.geometry("520x480")
        self.resizable(False, False)

        # Etiqueta
        self.lb_nombre = ttk.Label(self, text="Ingrese Nombre:")
        self.lb_nombre.grid(row=0, column=0, padx=20, pady=20, sticky="w")

        # Entrada de texto
        self.entrada = ttk.Entry(self, width=30)
        self.entrada.grid(row=1, column=0, padx=20, pady=5, sticky="w")

        # Botones
        self.btn_aceptar = ttk.Button(self, text="Aceptar", command=self.saludar)
        self.btn_aceptar.grid(row=2, column=0, padx=20, pady=20, sticky="w")

        self.btn_cancelar = ttk.Button(self, text="Cancelar", command=self.cancelar)
        self.btn_cancelar.grid(row=2, column=0, padx=120, pady=20, sticky="w")

    def saludar(self):
        """Muestra un saludo con el nombre ingresado"""
        nombre = self.entrada.get().strip()
        if nombre:
            messagebox.showinfo("Saludo", f"Hola, {nombre}")
        else:
            messagebox.showwarning("Aviso", "Por favor, ingrese su nombre")

    def cancelar(self):
        """Limpia el campo de texto"""
        self.entrada.delete(0, tk.END)


if __name__ == "__main__":
    app = PracticaApp()
    app.mainloop()