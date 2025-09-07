import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2
import numpy as np
import matplotlib.pyplot as plt

def mostrar_canais_rgb(imagem_path):
    img_bgr = cv2.imread(imagem_path)
    img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

    r = np.zeros_like(img_rgb)
    g = np.zeros_like(img_rgb)
    b = np.zeros_like(img_rgb)

    r[:, :, 0] = img_rgb[:, :, 0]
    g[:, :, 1] = img_rgb[:, :, 1]
    b[:, :, 2] = img_rgb[:, :, 2]

    fig, axs = plt.subplots(1, 4, figsize=(16, 4))
    axs[0].imshow(img_rgb)
    axs[0].set_title("Original (RGB)")
    axs[0].axis("off")

    axs[1].imshow(r)
    axs[1].set_title("Canal R (Vermelho)")
    axs[1].axis("off")

    axs[2].imshow(g)
    axs[2].set_title("Canal G (Verde)")
    axs[2].axis("off")

    axs[3].imshow(b)
    axs[3].set_title("Canal B (Azul)")
    axs[3].axis("off")

    plt.tight_layout()
    plt.show()

def carregar_imagem():
    caminho = filedialog.askopenfilename(filetypes=[("Imagens", "*.jpg *.jpeg *.png *.bmp")])
    if caminho:
        mostrar_canais_rgb(caminho)

janela = tk.Tk()
janela.title("Visualizador de Cores RGB")
janela.geometry("700x500")
janela.configure(bg="#f8f8f8")

titulo = tk.Label(janela, text="VISUALIZADOR DE CORES RGB", font=("Helvetica", 20, "bold"), bg="#f8f8f8", fg="#111")
titulo.pack(pady=(80, 80))

subtitulo = tk.Label(janela, text="Clique abaixo e escolha\numa imagem!", font=("Helvetica", 15), bg="#f8f8f8", fg="#333")
subtitulo.pack(pady=(20, 40))

def ao_passar(event):
    botao_upload.config(bg="#333", fg="white")

def ao_sair(event):
    botao_upload.config(bg="white", fg="#333")

botao_upload = tk.Button(janela, text="Fazer Upload de Imagem", font=("Helvetica", 13, "bold"),
                         bg="white", fg="#333", padx=30, pady=10, borderwidth=2, relief="ridge",
                         command=carregar_imagem)
botao_upload.pack()
botao_upload.bind("<Enter>", ao_passar)
botao_upload.bind("<Leave>", ao_sair)

janela.mainloop()
