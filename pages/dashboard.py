import customtkinter as ctk


class Dashboard(ctk.CTkFrame):

    def __init__(
        self,
        master,
        abrir_noticias=None,
        abrir_momento=None,
        abrir_promocoes=None,
        abrir_biblioteca=None,
    ):
        super().__init__(master)

        self.abrir_noticias = abrir_noticias
        self.abrir_momento = abrir_momento
        self.abrir_promocoes = abrir_promocoes
        self.abrir_biblioteca = abrir_biblioteca

        titulo = ctk.CTkLabel(
            self,
            text="PAINEL DE CONTROLE",
            font=("Arial", 30, "bold")
        )
        titulo.pack(pady=(30, 10))

        subtitulo = ctk.CTkLabel(
            self,
            text="Bem-vindo ao Pharma Rádio Studio",
            font=("Arial", 18)
        )
        subtitulo.pack(pady=(0, 30))

        self.criar_cards()

    def criar_cards(self):

        linha1 = ctk.CTkFrame(self, fg_color="transparent")
        linha1.pack(pady=20)

        self.card(linha1, "📰", "Notícias", self.abrir_noticias).grid(row=0, column=0, padx=15)
        self.card(linha1, "🙏", "Momento com Deus", self.abrir_momento).grid(row=0, column=1, padx=15)
        self.card(linha1, "💊", "Promoções", self.abrir_promocoes).grid(row=0, column=2, padx=15)

        linha2 = ctk.CTkFrame(self, fg_color="transparent")
        linha2.pack(pady=20)

        self.card(linha2, "📢", "Vinhetas").grid(row=0, column=0, padx=15)
        self.card(linha2, "🎵", "Chamadas").grid(row=0, column=1, padx=15)
        self.card(linha2, "📚", "Biblioteca", self.abrir_biblioteca).grid(row=0, column=2, padx=15)

    def card(self, master, emoji, titulo, comando=None):

        return ctk.CTkButton(
            master,
            text=f"{emoji}\n\n{titulo}",
            width=220,
            height=140,
            font=("Arial", 18, "bold"),
            command=comando
        )