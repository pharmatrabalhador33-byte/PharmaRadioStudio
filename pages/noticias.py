import customtkinter as ctk
from tkinter import filedialog
import asyncio
import edge_tts
import os


class PaginaNoticias(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        self.pasta_saida = "biblioteca/noticias"

        os.makedirs(self.pasta_saida, exist_ok=True)

        # ===========================
        # TÍTULO
        # ===========================

        titulo = ctk.CTkLabel(
            self,
            text="📰 CENTRAL DE NOTÍCIAS",
            font=("Segoe UI", 30, "bold")
        )
        titulo.pack(pady=(20, 10))

        subtitulo = ctk.CTkLabel(
            self,
            text="Cole abaixo a notícia que será transformada em locução.",
            font=("Segoe UI", 15)
        )
        subtitulo.pack()

        # ===========================
        # TEXTO
        # ===========================

        self.texto = ctk.CTkTextbox(
            self,
            width=1000,
            height=420,
            font=("Segoe UI", 16)
        )

        self.texto.pack(pady=20)

        # ===========================
        # BOTÕES
        # ===========================

        linha = ctk.CTkFrame(self, fg_color="transparent")
        linha.pack(pady=15)

        ctk.CTkButton(
            linha,
            text="🗑 Limpar",
            width=170,
            command=self.limpar
        ).grid(row=0, column=0, padx=10)

        ctk.CTkButton(
            linha,
            text="💾 Salvar Texto",
            width=170,
            command=self.salvar_texto
        ).grid(row=0, column=1, padx=10)

        ctk.CTkButton(
            linha,
            text="🎤 Gerar MP3",
            width=220,
            command=self.gerar_audio
        ).grid(row=0, column=2, padx=10)

        self.status = ctk.CTkLabel(
            self,
            text=""
        )

        self.status.pack(pady=20)

    # ==================================

    def limpar(self):
        self.texto.delete("1.0", "end")

    # ==================================

    def salvar_texto(self):

        texto = self.texto.get("1.0", "end").strip()

        if texto == "":
            self.status.configure(text="Digite uma notícia.")
            return

        arquivo = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Texto", "*.txt")]
        )

        if arquivo:

            with open(arquivo, "w", encoding="utf-8") as f:
                f.write(texto)

            self.status.configure(text="Texto salvo com sucesso.")

    # ==================================

    async def gerar_mp3(self, texto, destino):

        comunicar = edge_tts.Communicate(
            text=texto,
            voice="pt-BR-AntonioNeural"
        )

        await comunicar.save(destino)

    # ==================================

    def gerar_audio(self):

        texto = self.texto.get("1.0", "end").strip()

        if texto == "":
            self.status.configure(text="Digite uma notícia.")
            return

        arquivo = filedialog.asksaveasfilename(
            initialdir=self.pasta_saida,
            defaultextension=".mp3",
            filetypes=[("MP3", "*.mp3")],
            initialfile="noticia.mp3"
        )

        if not arquivo:
            return

        try:

            asyncio.run(
                self.gerar_mp3(texto, arquivo)
            )

            self.status.configure(
                text="✅ MP3 gerado com sucesso."
            )

        except Exception as erro:

            self.status.configure(
                text=f"Erro: {erro}"
            )