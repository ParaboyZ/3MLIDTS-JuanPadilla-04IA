import tkinter as tk
from tkinter import messagebox

class FormularioIA:
    def __init__(self, root):
        self.root = root
        self.root.title("Actividad 04 - Versión IA")
        self.root.geometry("480x680") 
        self.root.configure(bg="#f0f2f5")
        self.root.resizable(False, False)

        self.rbGenero = tk.StringVar()

        self.color_card = "#ffffff"
        self.color_azul = "#1a73e8"      # Azul para Guardar
        self.color_rojo = "#d93025"      # Rojo para Borrar (opcional)
        self.color_texto = "#3c4043"
        self.fuente_labels = ("Segoe UI", 9, "bold")

        self.crear_interfaz()

    def crear_interfaz(self):
        self.card = tk.Frame(self.root, bg=self.color_card, padx=35, pady=25, 
                             highlightbackground="#e0e0e0", highlightthickness=1)
        self.card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.9, relheight=0.95)

        tk.Label(self.card, text="FORMULARIO DE REGISTRO", font=("Segoe UI", 15, "bold"), 
                 bg=self.color_card, fg=self.color_azul).pack(pady=(0, 15))

        # --- CAMPOS DE DATOS ---
        self.entries = {}
        campos = [
            ("Nombre", "Nombre"), ("Apellido", "Apellido"), 
            ("Edad", "Edad"), ("Estatura (m)", "Estatura"), 
            ("Teléfono", "Teléfono")
        ]

        for etiqueta, clave in campos:
            tk.Label(self.card, text=f"{etiqueta}:", font=self.fuente_labels, 
                     bg=self.color_card, fg=self.color_texto).pack(anchor="w")
            
            entry = tk.Entry(self.card, font=("Segoe UI", 10), bd=1, relief="solid")
            entry.pack(fill="x", pady=(2, 8), ipady=4)
            self.entries[clave] = entry

        # --- SECCIÓN GÉNERO ---
        tk.Label(self.card, text="Género:", font=self.fuente_labels, 
                 bg=self.color_card, fg=self.color_texto).pack(anchor="w", pady=(5, 0))
        
        frame_gen = tk.Frame(self.card, bg=self.color_card)
        frame_gen.pack(fill="x", pady=5)

        tk.Radiobutton(frame_gen, text="Masculino", variable=self.rbGenero, 
                       value="Masculino", bg=self.color_card).pack(side="left", padx=(0, 20))
        tk.Radiobutton(frame_gen, text="Femenino", variable=self.rbGenero, 
                       value="Femenino", bg=self.color_card).pack(side="left")

        # --- LOS BOTONES FINALES ---
        
        # Botón Guardar / Registrar
        self.btn_registrar = tk.Button(
            self.card, text="GUARDAR FORMULARIO", font=("Segoe UI", 10, "bold"),
            bg=self.color_azul, fg="white", bd=0, cursor="hand2", 
            activebackground="#174ea6", activeforeground="white",
            command=self.enviar
        )
        self.btn_registrar.pack(fill="x", pady=(25, 10), ipady=10)

        # Botón Borrar / Limpiar
        self.btn_borrar = tk.Button(
            self.card, text="BORRAR FORMULARIO", font=("Segoe UI", 9),
            bg="#f1f3f4", fg="#5f6368", bd=0, cursor="hand2", 
            activebackground="#e8eaed",
            command=self.borrar
        )
        self.btn_borrar.pack(fill="x", ipady=6)
        
        # Marca de agua final
        tk.Label(self.card, text="DataCodeMx IA Edition", font=("Segoe UI", 7, "italic"), 
                 bg=self.color_card, fg="#bdc1c6").pack(side="bottom", pady=5)

    def borrar(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.rbGenero.set("")
        self.entries["Nombre"].focus()

    def enviar(self):
        # Extraemos los datos para validar
        vals = {k: v.get() for k, v in self.entries.items()}
        gen = self.rbGenero.get()

        if any(v == "" for v in vals.values()) or not gen:
            messagebox.showwarning("IA Alert", "Faltan datos por completar.")
        else:
            messagebox.showinfo("DataCodeMx", "¡Formulario guardado con éxito!")
            self.borrar()

if __name__ == "__main__":
    ventana = tk.Tk()
    app = FormularioIA(ventana)
    ventana.mainloop()