import customtkinter as ctk


class MenuLateral(ctk.CTkFrame):

    def __init__(
        self,
        master,
        abrir_dashboard,
        abrir_noticias,
    ):

        super().__init__(
            master,
            width=240,
            corner_radius=0,
            fg_color="#1f3b73"
        )

        self.pack_propagate(False)

        # ==========================
        # LOGO
        # ==========================

        titulo = ctk.CTkLabel(
            self,
            text="🎙\nPHARMA\nRÁDIO\nSTUDIO",
            font=("Segoe UI", 24, "bold"),
            justify="center"
        )

        titulo.pack(pady=(30, 40))

        # ==========================
        # BOTÕES
        # ==========================

        self.btn_dashboard = self.criar_botao(
            "🏠 Dashboard",
            abrir_dashboard
        )

        self.btn_noticias = self.criar_botao(
            "📰 Notícias",
            abrir_noticias
        )

        self.btn_momento = self.criar_botao(
            "🙏 Momento com Deus"
        )

        self.btn_promocoes = self.criar_botao(
            "💊 Promoções"
        )

        self.btn_vinhetas = self.criar_botao(
            "📢 Vinhetas"
        )

        self.btn_chamadas = self.criar_botao(
            "🎵 Chamadas"
        )

        self.btn_biblioteca = self.criar_botao(
            "📚 Biblioteca"
        )

        self.btn_config = self.criar_botao(
            "⚙ Configurações"
        )

        ctk.CTkLabel(
            self,
            text="Versão 1.0",
            font=("Segoe UI", 12)
        ).pack(side="bottom", pady=20)

    # ====================================

    def criar_botao(self, texto, comando=None):

        botao = ctk.CTkButton(
            self,
            text=texto,
            height=45,
            corner_radius=10,
            font=("Segoe UI", 15, "bold"),
            command=comando
        )

        botao.pack(fill="x", padx=15, pady=6)

        return botao