import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from app import models


class ClientesView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self._construir_interfaz()

    def _construir_interfaz(self):
        top_bar = ctk.CTkFrame(self)
        top_bar.pack(fill="x", padx=10, pady=(10, 5))

        ctk.CTkLabel(top_bar, text="Gestión de Clientes", font=("Segoe UI", 18, "bold")).pack(
            side="left", padx=15, pady=10
        )

        self.entry_buscar = ctk.CTkEntry(top_bar, placeholder_text="Buscar por nombre, DNI o teléfono...", width=260)
        self.entry_buscar.pack(side="right", padx=10)
        self.entry_buscar.bind("<Return>", lambda _: self.cargar_datos())

        ctk.CTkButton(top_bar, text="Buscar", width=80, command=self.cargar_datos).pack(side="right", padx=5)

        # Tabla de clientes
        tabla_frame = ctk.CTkFrame(self)
        tabla_frame.pack(fill="both", expand=True, padx=10, pady=5)

        columnas = ("id", "nombre", "dni", "telefono", "email")
        self.tree = ttk.Treeview(tabla_frame, columns=columnas, show="headings", height=13)
        for col, texto, ancho in [
            ("id", "ID", 50),
            ("nombre", "Nombre completo", 240),
            ("dni", "DNI / NIF", 120),
            ("telefono", "Teléfono", 130),
            ("email", "Correo electrónico", 240),
        ]:
            self.tree.heading(col, text=texto)
            self.tree.column(col, width=ancho, anchor="w")

        self.tree.pack(fill="both", expand=True, padx=8, pady=8)

        # Formulario de alta rápida
        form_frame = ctk.CTkFrame(self)
        form_frame.pack(fill="x", padx=10, pady=(5, 10))

        ctk.CTkLabel(form_frame, text="Registrar Nuevo Cliente", font=("Segoe UI", 14, "bold")).pack(
            anchor="w", padx=12, pady=(10, 5)
        )

        fila = ctk.CTkFrame(form_frame, fg_color="transparent")
        fila.pack(fill="x", padx=12, pady=(0, 12))

        self.entry_nombre = ctk.CTkEntry(fila, placeholder_text="Nombre y apellidos *", width=230)
        self.entry_nombre.pack(side="left", padx=(0, 8))

        self.entry_dni = ctk.CTkEntry(fila, placeholder_text="DNI *", width=120)
        self.entry_dni.pack(side="left", padx=8)

        self.entry_telefono = ctk.CTkEntry(fila, placeholder_text="Teléfono *", width=130)
        self.entry_telefono.pack(side="left", padx=8)

        self.entry_email = ctk.CTkEntry(fila, placeholder_text="Email (opcional)", width=210)
        self.entry_email.pack(side="left", padx=8)

        ctk.CTkButton(fila, text="Añadir Cliente", command=self._guardar_cliente).pack(side="left", padx=(8, 0))

    def cargar_datos(self):
        try:
            for item in self.tree.get_children():
                self.tree.delete(item)
            for c in models.listar_clientes(self.entry_buscar.get()):
                self.tree.insert(
                    "", "end", values=(c["id_cliente"], c["nombre"], c["dni"], c["telefono"], c["email"] or "-")
                )
        except Exception as exc:
            messagebox.showerror("Error", f"No se pudieron cargar los clientes:\n{exc}")

    def _guardar_cliente(self):
        try:
            models.crear_cliente(
                self.entry_nombre.get(),
                self.entry_telefono.get(),
                self.entry_email.get(),
                self.entry_dni.get(),
            )
            for entry in (self.entry_nombre, self.entry_dni, self.entry_telefono, self.entry_email):
                entry.delete(0, tk.END)
            self.cargar_datos()
            messagebox.showinfo("Éxito", "Cliente registrado correctamente.")
        except Exception as exc:
            messagebox.showerror("Error al registrar cliente", str(exc))
