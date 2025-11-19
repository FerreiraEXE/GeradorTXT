# ==============================
#  INTERFACE GRÁFICA (TKINTER)
# ==============================

import tkinter as tk
from tkinter import filedialog, messagebox

caminho_csv_escolhido = ""
pasta_saida_escolhida = ""

# ---------- Funções de botão ----------

def escolher_csv():
    global caminho_csv_escolhido
    caminho_csv_escolhido = filedialog.askopenfilename(
        title="Selecione o arquivo CSV",
        filetypes=[("Arquivos CSV", "*.csv")]
    )
    lbl_csv["text"] = caminho_csv_escolhido or "Nenhum arquivo selecionado"

def escolher_saida():
    global pasta_saida_escolhida
    pasta_saida_escolhida = filedialog.askdirectory(
        title="Selecione a pasta de saída"
    )
    lbl_saida["text"] = pasta_saida_escolhida or "Nenhuma pasta selecionada"

def executar():
    if not caminho_csv_escolhido:
        messagebox.showerror("Erro", "Selecione um arquivo CSV")
        return

    if not pasta_saida_escolhida:
        messagebox.showerror("Erro", "Selecione a pasta de saída")
        return

    try:
        caminho_txt = processar_csv_unitario(caminho_csv_escolhido, pasta_saida_escolhida)
        messagebox.showinfo("Sucesso", f"Arquivo processado!\nSalvo em:\n{caminho_txt}")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro:\n{e}")


# ---------- Construção da interface ----------

janela = tk.Tk()
janela.title("Gerador de TXT - Funcional")
janela.geometry("600x340")
janela.resizable(False, False)

# Fonte padrão elegante
fonte_titulo = ("Segoe UI", 11, "bold")
fonte_texto = ("Segoe UI", 10)
fonte_botao = ("Segoe UI", 10, "bold")

container = tk.Frame(janela, pady=20)
container.pack(expand=True)

# -------------- Seleção CSV --------------
lbl_titulo_csv = tk.Label(container, text="Selecione o arquivo CSV", font=fonte_titulo)
lbl_titulo_csv.grid(row=0, column=0, pady=(0, 8), sticky="w")

btn_csv = tk.Button(
    container,
    text="Selecionar CSV",
    command=escolher_csv,
    font=fonte_botao,
    width=20
)
btn_csv.grid(row=1, column=0)

lbl_csv = tk.Label(container, text="Nenhum arquivo selecionado", font=fonte_texto, fg="#555")
lbl_csv.grid(row=2, column=0, pady=(5, 20))

# -------------- Seleção Pasta --------------
lbl_titulo_saida = tk.Label(container, text="Selecione a pasta de saída", font=fonte_titulo)
lbl_titulo_saida.grid(row=3, column=0, pady=(0, 8), sticky="w")

btn_saida = tk.Button(
    container,
    text="Selecionar Pasta",
    command=escolher_saida,
    font=fonte_botao,
    width=20
)
btn_saida.grid(row=4, column=0)

lbl_saida = tk.Label(container, text="Nenhuma pasta selecionada", font=fonte_texto, fg="#555")
lbl_saida.grid(row=5, column=0, pady=(5, 25))

# -------------- Botão de Processar --------------
btn_processar = tk.Button(
    container,
    text="PROCESSAR",
    command=executar,
    bg="#1e8c3a",
    fg="white",
    font=fonte_botao,
    width=20,
    height=2
)
btn_processar.grid(row=6, column=0)

janela.mainloop()

#Executar pyinstaller -F -w -i meu_icone.ico gerador_interface.py para criar executável

