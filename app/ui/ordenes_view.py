import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from app import models


class OrdenesView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.equipos_map = {}
        self.tecnicos_map = {}
        self.orden_seleccionada_id = None

        self._construir_interfaz()

    def _construir_interfaz(self):
        # Barra superior: título, filtro por estado y buscador
        top_bar = ctk.CTkFrame(self)
        top_bar.pack(fill="x", padx=10, pady=(10, 5))

        ctk.CTkLabel(top_bar, text="Órdenes de Reparación", font=("Segoe UI", 18, "bold")).pack(
            side="left", padx=15, pady=10
        )

        self.combo_filtro_estado = ctk.CTkComboBox(
            top_bar,
            values=["Todos"] + list(models.ESTADOS_VALIDOS),
            command=lambda _: self.cargar_datos(),
            width=160,
        )
        self.combo_filtro_estado.set("Todos")
        self.combo_filtro_estado.pack(side="right", padx=10)

        self.entry_buscar = ctk.CTkEntry(top_bar, placeholder_text="Buscar cliente, nº serie o avería...", width=240)
        self.entry_buscar.pack(side="right", padx=5)
        self.entry_buscar.bind("<Return>", lambda _: self.cargar_datos())

        ctk.CTkButton(top_bar, text="Buscar", width=80, command=self.cargar_datos).pack(side="right", padx=5)

        # Tabla de órdenes (Treeview estilizado)
        tabla_frame = ctk.CTkFrame(self)
        tabla_frame.pack(fill="both", expand=True, padx=10, pady=5)

        columnas = ("id", "fecha", "cliente", "equipo", "averia", "estado", "coste", "tecnico")
        self.tree = ttk.Treeview(tabla_frame, columns=columnas, show="headings", height=11)

        encabezados = {
            "id": ("ID", 45),
            "fecha": ("Entrada", 115),
            "cliente": ("Cliente", 145),
            "equipo": ("Equipo / Nº Serie", 200),
            "averia": ("Avería reportada", 210),
            "estado": ("Estado", 115),
            "coste": ("Coste (€)", 75),
            "tecnico": ("Técnico", 120),
        }
        for col, (texto, ancho) in encabezados.items():
            self.tree.heading(col, text=texto)
            self.tree.column(col, width=ancho, anchor="w")

        self.tree.pack(fill="both", expand=True, padx=8, pady=8)
        self.tree.bind("<<TreeviewSelect>>", self._al_seleccionar_fila)

        # Panel inferior dividido: Nueva Orden (izquierda) | Actualizar Orden (derecha)
        bottom_frame = ctk.CTkFrame(self, fg_color="transparent")
        bottom_frame.pack(fill="x", padx=10, pady=(5, 10))
        bottom_frame.grid_columnconfigure((0, 1), weight=1)

        # --- Formulario Nueva Orden ---
        card_nueva = ctk.CTkFrame(bottom_frame)
        card_nueva.grid(row=0, column=0, sticky="nsew", padx=(0, 5))

        ctk.CTkLabel(card_nueva, text="Nueva Orden de Reparación", font=("Segoe UI", 14, "bold")).pack(
            anchor="w", padx=12, pady=(10, 5)
        )

        self.combo_equipo = ctk.CTkComboBox(card_nueva, values=["Sin equipos"], width=360)
        self.combo_equipo.pack(fill="x", padx=12, pady=4)

        self.combo_tecnico = ctk.CTkComboBox(card_nueva, values=["Sin técnicos"], width=360)
        self.combo_tecnico.pack(fill="x", padx=12, pady=4)

        self.entry_averia = ctk.CTkEntry(card_nueva, placeholder_text="Descripción de la avería reportada *")
        self.entry_averia.pack(fill="x", padx=12, pady=4)

        self.entry_coste_nuevo = ctk.CTkEntry(card_nueva, placeholder_text="Coste estimado inicial (€) - Ej: 45.00")
        self.entry_coste_nuevo.pack(fill="x", padx=12, pady=4)

        ctk.CTkButton(card_nueva, text="Crear Orden", command=self._guardar_nueva_orden).pack(
            fill="x", padx=12, pady=(6, 12)
        )

        # --- Formulario Actualizar Orden Seleccionada ---
        card_editar = ctk.CTkFrame(bottom_frame)
        card_editar.grid(row=0, column=1, sticky="nsew", padx=(5, 0))

        self.lbl_edit_titulo = ctk.CTkLabel(
            card_editar, text="Actualizar Orden (Selecciona una fila)", font=("Segoe UI", 14, "bold")
        )
        self.lbl_edit_titulo.pack(anchor="w", padx=12, pady=(10, 5))

        self.combo_estado_edit = ctk.CTkComboBox(card_editar, values=list(models.ESTADOS_VALIDOS))
        self.combo_estado_edit.pack(fill="x", padx=12, pady=4)

        self.entry_diagnostico = ctk.CTkEntry(card_editar, placeholder_text="Diagnóstico técnico y actuación realizada")
        self.entry_diagnostico.pack(fill="x", padx=12, pady=4)

        self.entry_coste_edit = ctk.CTkEntry(card_editar, placeholder_text="Coste estimado actualizado (€)")
        self.entry_coste_edit.pack(fill="x", padx=12, pady=4)

        ctk.CTkButton(
            card_editar, text="Guardar Cambios", fg_color="#2e7d32", hover_color="#1b5e20", command=self._actualizar_orden
        ).pack(fill="x", padx=12, pady=(6, 12))

    def cargar_datos(self):
        try:
            # Cargar desplegables
            equipos = models.listar_equipos()
            self.equipos_map = {
                f"#{e['id_equipo']} - {e['marca']} {e['modelo']} ({e['num_serie']}) - {e['nombre_cliente']}": e["id_equipo"]
                for e in equipos
            }
            valores_eq = list(self.equipos_map.keys()) or ["No hay equipos registrados"]
            self.combo_equipo.configure(values=valores_eq)
            self.combo_equipo.set(valores_eq[0])

            tecnicos = models.listar_tecnicos()
            self.tecnicos_map = {f"{t['nombre']} ({t['rol']})": t["id_tecnico"] for t in tecnicos}
            valores_tec = list(self.tecnicos_map.keys()) or ["No hay técnicos"]
            self.combo_tecnico.configure(values=valores_tec)
            self.combo_tecnico.set(valores_tec[0])

            # Cargar tabla
            for item in self.tree.get_children():
                self.tree.delete(item)

            ordenes = models.listar_ordenes(
                estado=self.combo_filtro_estado.get(), filtro=self.entry_buscar.get()
            )
            for o in ordenes:
                self.tree.insert(
                    "",
                    "end",
                    values=(
                        o["id_orden"],
                        o["fecha_entrada"],
                        o["cliente_nombre"],
                        o["equipo_info"],
                        o["averia_reportada"],
                        o["estado"],
                        f"{o['coste_estimado']:.2f}",
                        o["tecnico_nombre"],
                    ),
                    tags=(o["diagnostico"],),
                )
        except Exception as exc:
            messagebox.showerror("Error de base de datos", f"No se pudieron cargar las órdenes:\n{exc}")

    def _al_seleccionar_fila(self, _event):
        seleccion = self.tree.selection()
        if not seleccion:
            return
        valores = self.tree.item(seleccion[0], "values")
        tags = self.tree.item(seleccion[0], "tags")

        self.orden_seleccionada_id = int(valores[0])
        self.lbl_edit_titulo.configure(text=f"Editando Orden #{self.orden_seleccionada_id}")
        self.combo_estado_edit.set(valores[5])
        self.entry_coste_edit.delete(0, tk.END)
        self.entry_coste_edit.insert(0, valores[6])
        self.entry_diagnostico.delete(0, tk.END)
        if tags:
            self.entry_diagnostico.insert(0, tags[0])

    def _guardar_nueva_orden(self):
        try:
            id_equipo = self.equipos_map.get(self.combo_equipo.get())
            id_tecnico = self.tecnicos_map.get(self.combo_tecnico.get())
            if not id_equipo or not id_tecnico:
                raise ValueError("Debes seleccionar un equipo y un técnico válidos.")

            coste_txt = self.entry_coste_nuevo.get().strip().replace(",", ".") or "0"
            models.crear_orden(self.entry_averia.get(), float(coste_txt), id_equipo, id_tecnico)

            self.entry_averia.delete(0, tk.END)
            self.entry_coste_nuevo.delete(0, tk.END)
            self.cargar_datos()
            messagebox.showinfo("Éxito", "Orden de reparación registrada correctamente.")
        except Exception as exc:
            messagebox.showerror("Error al crear orden", str(exc))

    def _actualizar_orden(self):
        try:
            if not self.orden_seleccionada_id:
                raise ValueError("Selecciona primero una orden de la tabla.")

            coste_txt = self.entry_coste_edit.get().strip().replace(",", ".") or "0"
            models.actualizar_orden(
                self.orden_seleccionada_id,
                self.combo_estado_edit.get(),
                self.entry_diagnostico.get(),
                float(coste_txt),
            )
            self.cargar_datos()
            messagebox.showinfo("Actualizada", f"Orden #{self.orden_seleccionada_id} actualizada.")
        except Exception as exc:
            messagebox.showerror("Error al actualizar", str(exc))
