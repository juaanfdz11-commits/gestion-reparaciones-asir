import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from app import models


class EquiposView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.clientes_map = {}
        self._construir_interfaz()

    def _construir_interfaz(self):
        top_bar = ctk.CTkFrame(self)
        top_bar.pack(fill="x", padx=10, pady=(10, 5))

        ctk.CTkLabel(top_bar, text="Inventario de Equipos", font=("Segoe UI", 18, "bold")).pack(
            side="left", padx=15, pady=10
        )

        self.entry_buscar = ctk.CTkEntry(top_bar, placeholder_text="Buscar nº serie, marca o cliente...", width=260)
        self.entry_buscar.pack(side="right", padx=10)
        self.entry_buscar.bind("<Return>", lambda _: self.cargar_datos())

        ctk.CTkButton(top_bar, text="Buscar", width=80, command=self.cargar_datos).pack(side="right", padx=5)

        tabla_frame = ctk.CTkFrame(self)
        tabla_frame.pack(fill="both", expand=True, padx=10, pady=5)

        columnas = ("id", "tipo", "marca", "modelo", "num_serie", "cliente")
        self.tree = ttk.Treeview(tabla_frame, columns=columnas, show="headings", height=13)
        for col, texto, ancho in [
            ("id", "ID", 50),
            ("tipo", "Tipo", 110),
            ("marca", "Marca", 130),
            ("modelo", "Modelo", 180),
            ("num_serie", "Nº Serie", 160),
            ("cliente", "Propietario", 220),
        ]:
            self.tree.heading(col, text=texto)
            self.tree.column(col, width=ancho, anchor="w")

        self.tree.pack(fill="both", expand=True, padx=8, pady=8)

        # Formulario de alta de equipo
        form_frame = ctk.CTkFrame(self)
        form_frame.pack(fill="x", padx=10, pady=(5, 10))

        ctk.CTkLabel(form_frame, text="Registrar Nuevo Equipo", font=("Segoe UI", 14, "bold")).pack(
            anchor="w", padx=12, pady=(10, 5)
        )

        fila = ctk.CTkFrame(form_frame, fg_color="transparent")
        fila.pack(fill="x", padx=12, pady=(0, 12))

        self.combo_cliente = ctk.CTkComboBox(fila, values=["Sin clientes"], width=220)
        self.combo_cliente.pack(side="left", padx=(0, 6))

        self.combo_tipo = ctk.CTkComboBox(
            fila, values=["Portátil", "Sobremesa", "Móvil", "Tablet", "Consola", "Monitor", "Otro"], width=120
        )
        self.combo_tipo.pack(side="left", padx=6)

        self.entry_marca = ctk.CTkEntry(fila, placeholder_text="Marca *", width=120)
        self.entry_marca.pack(side="left", padx=6)

        self.entry_modelo = ctk.CTkEntry(fila, placeholder_text="Modelo *", width=150)
        self.entry_modelo.pack(side="left", padx=6)

        self.entry_serie = ctk.CTkEntry(fila, placeholder_text="Nº Serie *", width=140)
        self.entry_serie.pack(side="left", padx=6)

        ctk.CTkButton(fila, text="Añadir Equipo", command=self._guardar_equipo).pack(side="left", padx=(6, 0))

    def cargar_datos(self):
        try:
            clientes = models.listar_clientes()
            self.clientes_map = {f"{c['nombre']} ({c['dni']})": c["id_cliente"] for c in clientes}
            valores = list(self.clientes_map.keys()) or ["No hay clientes"]
            self.combo_cliente.configure(values=valores)
            self.combo_cliente.set(valores[0])

            for item in self.tree.get_children():
                self.tree.delete(item)
            for e in models.listar_equipos(self.entry_buscar.get()):
                self.tree.insert(
                    "",
                    "end",
                    values=(
                        e["id_equipo"],
                        e["tipo"],
                        e["marca"],
                        e["modelo"],
                        e["num_serie"],
                        f"{e['nombre_cliente']} ({e['dni_cliente']})",
                    ),
                )
        except Exception as exc:
            messagebox.showerror("Error", f"No se pudieron cargar los equipos:\n{exc}")

    def _guardar_equipo(self):
        try:
            id_cliente = self.clientes_map.get(self.combo_cliente.get())
            if not id_cliente:
                raise ValueError("Selecciona un cliente válido antes de registrar el equipo.")

            models.crear_equipo(
                self.combo_tipo.get(),
                self.entry_marca.get(),
                self.entry_modelo.get(),
                self.entry_serie.get(),
                id_cliente,
            )
            for entry in (self.entry_marca, self.entry_modelo, self.entry_serie):
                entry.delete(0, tk.END)
            self.cargar_datos()
            messagebox.showinfo("Éxito", "Equipo registrado correctamente.")
        except Exception as exc:
            messagebox.showerror("Error al registrar equipo", str(exc))
