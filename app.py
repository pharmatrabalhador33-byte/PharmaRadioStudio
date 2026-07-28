import customtkinter as ctk
from tkinter import filedialog
import asyncio
import edge_tts

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


async def gerar_mp3(texto, arquivo):
    communicate = edge_tts.Communicate(
        text=texto,
        voice="pt-BR-AntonioNeural"
    )
    await communicate.save(arquivo)


def gerar_audio():
    texto = caixa.get("1.0", "end").strip()

    if texto == "":
        status.configure(text="Digite algum texto primeiro.")
        return

    arquivo = filedialog.asksaveasfilename(
        defaultextension=".mp3",
        filetypes=[("MP3", "*.mp3")],
        initialfile="locucao.mp3"
    )

    if not arquivo:
        return

    try:
        asyncio.run(gerar_mp3(texto, arquivo))
        status.configure(text="✅ MP3 gerado com sucesso!")
    except Exception as e:
        status.configure(text=f"Erro: {e}")


app = ctk.CTk()
app.title("🎙 Pharma Rádio Studio")
app.geometry("900x600")

titulo = ctk.CTkLabel(
    app,
    text="🎙 PHARMA RÁDIO STUDIO",
    font=("Arial", 28, "bold")
)
titulo.pack(pady=20)

caixa = ctk.CTkTextbox(app, width=800, height=350)
caixa.pack(pady=20)

caixa.insert(
    "1.0",
    "Bom dia! Você está ouvindo a Pharma Rádio. Tenha um excelente dia!"
)

botao = ctk.CTkButton(
    app,
    text="🎤 GERAR MP3",
    command=gerar_audio,
    width=250,
    height=50
)
botao.pack(pady=20)

status = ctk.CTkLabel(app, text="")
status.pack(pady=10)

app.mainloop()