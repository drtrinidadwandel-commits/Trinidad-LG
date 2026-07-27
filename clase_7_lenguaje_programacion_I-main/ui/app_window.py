
from services.user_service import UserService
import tkinter as tk
from tkinter import ttk

class AppWindow(tk.Tk):
    def __init__(self, service: UserService) -> None:
        super().__init__()
        self.service = service

        self.title("Gestión de Usuarios")
        self.geometry("750x550")

        self.create_widget()

    def create_widget(self):
        # ---- Formulario ----
        frame_form = tk.Frame(self)
        frame_form.pack(pady=10)

        # Nombre
        label_fname = tk.Label(frame_form, text="Nombre")
        label_fname.grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.entry_fname = tk.Entry(frame_form, width=30)
        self.entry_fname.grid(row=0, column=1, padx=5, pady=5)

        # Apellido
        label_lname = tk.Label(frame_form, text="Apellido")
        label_lname.grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.entry_lname = tk.Entry(frame_form, width=30)
        self.entry_lname.grid(row=1, column=1, padx=5, pady=5)

        # Edad
        label_age = tk.Label(frame_form, text="Edad")
        label_age.grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.entry_age = tk.Entry(frame_form, width=30)
        self.entry_age.grid(row=2, column=1, padx=5, pady=5)

        # Email
        label_email = tk.Label(frame_form, text="Email")
        label_email.grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.entry_email = tk.Entry(frame_form, width=30)
        self.entry_email.grid(row=3, column=1, padx=5, pady=5)

        # Botón
        self.button_create = tk.Button(
            frame_form, text="Crear usuario", command=self.create_new_user
        )
        self.button_create.grid(row=4, column=0, columnspan=2, pady=10)

        # ---- Treeview (tabla de usuarios) ----
        self.create_data_table()
        self.render_data_table()

    def clear_entries(self):
        self.entry_fname.delete(0, "end")
        self.entry_lname.delete(0, "end")
        self.entry_age.delete(0, "end")
        self.entry_email.delete(0, "end")
        self.entry_fname.focus()

    def create_new_user(self):
        fname = self.entry_fname.get()
        lname = self.entry_lname.get()
        age_str = self.entry_age.get()
        email = self.entry_email.get()

        if not fname.strip() or not lname.strip() or not age_str.strip() or not email.strip():
            # Opcional: mostrar mensaje de error
            return

        age = int(age_str)

        # Lógica de negocio: llamar al servicio
        self.service.create_one(fname, lname, age, email)

        # Refrescar el Treeview
        self.render_data_table()

        # Limpiar campos
        self.clear_entries()

    def create_data_table(self):
        self.tree = ttk.Treeview(
            self,
            columns=("fname", "lname", "age", "email"),
            show="headings",
        )

        self.tree.column("fname", anchor="w", width=120)
        self.tree.column("lname", anchor="w", width=120)
        self.tree.column("age", anchor="center", width=60)
        self.tree.column("email", anchor="w", width=250)

        self.tree.heading("fname", text="Nombre")
        self.tree.heading("lname", text="Apellido")
        self.tree.heading("age", text="Edad")
        self.tree.heading("email", text="Email")

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def render_data_table(self):
        users = self.service.find_all()

        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Insertar registros
        for user in users:
            self.tree.insert(
                "", "end",
                values=(user.fname, user.lname, user.age, user.email)
            )