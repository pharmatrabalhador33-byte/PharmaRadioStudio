import customtkinter as ctk

from components.menu import MenuLateral
from pages.dashboard import Dashboard
from pages.noticias import PaginaNoticias

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class PharmaRadioStudio(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("🎙 Pharma Rádio Studio")
        self.geometry("1450x850")
        self.minsize(1200, 700)

        # ===============================
        # MENU LATERAL
        # ===============================
        self.menu = MenuLateral(
            self,
            abrir_dashboard=self.abrir_dashboard,
            abrir_noticias=self.abrir_noticias,
        )
        self.menu.pack(side="left", fill="y")

        # ===============================
        # ÁREA PRINCIPAL
        # ===============================
        self.conteudo = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.conteudo.pack(side="left", fill="both", expand=True)

        # ===============================
        # PÁGINAS
        # ===============================
        self.dashboard = Dashboard(
            self.conteudo,
            abrir_noticias=self.abrir_noticias
        )

        self.noticias = PaginaNoticias(
            self.conteudo
        )

        # Tela inicial
        self.abrir_dashboard()

    # ===============================
    # NAVEGAÇÃO
    # ===============================

    def esconder_paginas(self):
        for pagina in self.conteudo.winfo_children():
            pagina.pack_forget()

    def abrir_dashboard(self):
        self.esconder_paginas()
        self.dashboard.pack(fill="both", expand=True)

    def abrir_noticias(self):
        self.esconder_paginas()
        self.noticias.pack(fill="both", expand=True)


if __name__ == "__main__":
    app = PharmaRadioStudio()
    app.mainloop()