from tkinter import ttk
import customtkinter as ctk
from app.database import test_connection
from app.ui.ordenes_view import OrdenesView
from app.ui.clientes_view import ClientesView
from app.ui.equipos_view import EquiposView


class ReparacionesApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Gestión de Órdenes de Reparación - Proyecto ASIR")
        self.geometry("1180x700")
        self.minsize(1020, 620)

        self._configurar_estilo_tablas()
        self._construir_layout()
        self._verificar_conexion_inicial()

    def _configurar_estilo_tablas(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="#2b2b2b",
            foreground="white",
            fieldbackground="#2b2b2b",
            rowheight=28,
            borderwidth=0,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Treeview.Heading",
            background="#1f538d",
            foreground="white",
            font=("Segoe UI", 10, "bold"),
        )
        style.map("Treeview", background=[("selected", "#144870")])

    def _construir_layout(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Barra lateral de navegación
        sidebar = ctk.CTkFrame(self, width=210, corner_radius=0)
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_rowconfigure(5, weight=1)

        ctk.CTkLabel(sidebar, text="TALLER ASIR", font=("Segoe UI", 20, "bold")).grid(
            row=0, column=0, padx=20, pady=(25, 5)
        )
        ctk.CTkLabel(sidebar, text="Gestión de Reparaciones", font=("Segoe UI", 12), text_color="gray70").grid(
            row=1, column=0, padx=20, pady=(0, 25)
        )

        self.btn_ordenes = ctk.CTkButton(
            sidebar, text="Órdenes de Reparación", anchor="w", command=lambda: self.mostrar_vista("ordenes")
        )
        self.btn_ordenes.grid(row=2, column=0, padx=15, pady=6, sticky="ew")

        self.btn_clientes = ctk.CTkButton(
            sidebar, text="Clientes", anchor="w", command=lambda: self.mostrar_vista("clientes")
        )
        self.btn_clientes.grid(row=3, column=0, padx=15, pady=6, sticky="ew")

        self.btn_equipos = ctk.CTkButton(
            sidebar, text="Equipos", anchor="w", command=lambda: self.mostrar_vista("equipos")
        )
        self.btn_equipos.grid(row=4, column=0, padx=15, pady=6, sticky="ew")

        # Indicador de estado de PostgreSQL abajo a la izquierda
        self.lbl_estado_db = ctk.CTkLabel(
            sidebar, text="BD: Comprobando...", font=("Segoe UI", 11), wraplength=180, justify="left"
        )
        self.lbl_estado_db.grid(row=6, column=0, padx=15, pady=20, sticky="sw")

        # Contenedor principal de vistas
        self.contenedor = ctk.CTkFrame(self, fg_color="transparent")
        self.contenedor.grid(row=0, column=1, sticky="nsew")

        self.vistas = {
            "ordenes": OrdenesView(self.contenedor),
            "clientes": ClientesView(self.contenedor),
            "equipos": EquiposView(self.contenedor),
        }

        self.mostrar_vista("ordenes")

    def _verificar_conexion_inicial(self):
        ok, mensaje = test_connection()
        if ok:
            self.lbl_estado_db.configure(text=f"● {mensaje}", text_color="#66bb6a")
            self.vistas["ordenes"].cargar_datos()
        else:
            self.lbl_estado_db.configure(text=f"● Sin conexión a PostgreSQL\n(Configura .env / Proxmox)", text_color="#ef5350")

    def mostrar_vista(self, nombre: str):
        for vista in self.vistas.values():
            vista.pack_forget()
        vista_activa = self.vistas[nombre]
        vista_activa.pack(fill="both", expand=True)
        vista_activa.cargar_datos()


def main():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    app = ReparacionesApp()
    app.mainloop()


if __name__ == "__main__":
    main()
