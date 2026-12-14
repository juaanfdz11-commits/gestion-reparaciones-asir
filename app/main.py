import customtkinter as ctk

def main():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    app = ctk.CTk()
    app.title("Gestión de Órdenes de Reparación - ASIR")
    app.geometry("950x600")

    label = ctk.CTkLabel(app, text="Sistema de Gestión de Reparaciones", font=("Segoe UI", 22, "bold"))
    label.pack(pady=40)

    app.mainloop()

if __name__ == "__main__":
    main()
