import tkinter as tk
janela = tk.Tk()
janela.title("Calculadora Interativa")
janela.geometry("400x300")

AZUL_FUNDO = "#1e1e2e"
AZUL_BOTAO = "#89b4fa"
AZUL_HOVER = "#2563EB"
BRANCO = "#FFFFFF"
VERMELHO_TEXTO = "#f38ba8"
VERMELHO_FUNDO = "#3b1e2a"

janela.config(bg= AZUL_FUNDO) 
calculadora = tk.Frame(janela, bg=AZUL_FUNDO)
calculadora.pack()

texto = tk.Label(
    calculadora,
    text="CALCULADORA INTERATIVA",
    font=("Segoe UI", 10, "bold"),
    bg=AZUL_FUNDO,
    fg=BRANCO,
)
texto.pack()
tk.Label(calculadora, text="", bg=AZUL_FUNDO).pack()

tk.Label(
    calculadora,
    text="Escolha o 1º número: ",
    font=("Segoe UI", 9, "bold"),
    bg=AZUL_FUNDO,
    fg=BRANCO,
).pack()

num1_entry = tk.Entry(
    calculadora,
    bg=AZUL_FUNDO,
    fg=BRANCO,
    justify="center",
    font=("Segoe UI", 12, "bold"),
    insertbackground=BRANCO,
    highlightbackground="#1e1e2e",
    highlightcolor="#6ea8fe",
    highlightthickness=2,
)
num1_entry.pack()
 
tk.Label(
    calculadora,
    text="Escolha o 2º número: ",
    font=("Segoe UI", 9, "bold"),
    bg=AZUL_FUNDO,
    fg=BRANCO,
).pack()
num2_entry = tk.Entry(calculadora,
                    bg=AZUL_FUNDO,
                    fg=BRANCO,
                    justify="center",
                    font=("Segoe UI", 12, "bold"),
                    insertbackground=BRANCO,
                    highlightbackground="#1e1e2e",
                    highlightcolor="#6ea8fe",
                    highlightthickness=2
)
num2_entry.pack()

frame_soma = tk.Frame(janela, bg=AZUL_FUNDO)
frame_subtrair = tk.Frame(janela, bg= AZUL_FUNDO)
frame_multiplicar = tk.Frame(janela, bg=AZUL_FUNDO)
frame_dividir = tk.Frame(janela, bg=AZUL_FUNDO)
frame_botoes = tk.Frame(calculadora, bg=AZUL_FUNDO)
frame_botoes.pack(pady= 10)

def criar_label(frame_pai, texto):
    lbl = tk.Label(
        frame_pai,
        text=texto,
        font=("Segoe UI", 20, "bold"),
        bg=AZUL_FUNDO,
        fg=BRANCO,
    )
    lbl.pack(pady=50)
    return lbl

def botao_voltar():
    frame_soma.pack_forget()
    frame_subtrair.pack_forget()
    frame_multiplicar.pack_forget()
    frame_dividir.pack_forget()
    calculadora.pack()

    num1_entry.delete(0, tk.END)
    num2_entry.delete(0, tk.END)
    num1_entry.focus()

erro_letra = tk.Label(
            text="DIGITE UM NÚMERO VÁLIDO: ",
            font=("Segoe UI", 9, "bold"),
            bg=VERMELHO_FUNDO,
            fg=VERMELHO_TEXTO,
        )

erro_zero = tk.Label(
            text="NÃO É POSSIVEL DIVIDIR POR 0.",
            font=("Segoe UI", 9, "bold"),
            bg=VERMELHO_FUNDO,
            fg=VERMELHO_TEXTO,
        )
def mais():
    try:
        num1 = float(num1_entry.get().replace(",", "."))
        num2 = float(num2_entry.get().replace(",", ".")) 
        resultado = num1 + num2
        erro_letra.pack_forget()
    except ValueError:
        erro_letra.pack()
        return
    for widget in frame_soma.winfo_children():
        widget.destroy()

    calculadora.pack_forget()
    frame_soma.pack()
    criar_label(frame_soma, f"Resultado\n {resultado}")
   
    tk.Button(
        frame_soma,
        text="VOLTAR",
        width=6,
        height=2,
        command=botao_voltar,
        font=("Segoe UI", 12, "bold"),
        bg=AZUL_BOTAO,
        fg=BRANCO,
        highlightbackground="#3b4261",
        highlightcolor="#6ea8fe",
        highlightthickness=2,
    ).pack(side="top", padx=10)

tk.Button(
    frame_botoes,
    text="+",
    width=5,
    height=2,
    command=mais,
    font=("Segoe UI", 12, "bold"),
    bg=AZUL_BOTAO,
    fg=BRANCO,
    highlightbackground="#3b4261",
    highlightcolor="#6ea8fe",
    highlightthickness=2,
).pack(side="left", padx=5)

def menos():
    try:
        num1 = float(num1_entry.get().replace(",", "."))
        num2 = float(num2_entry.get().replace(",", ".")) 
        resultado = num1 - num2
        erro_letra.pack_forget()
    except ValueError:
        erro_letra.pack()
        return
    for widget in frame_subtrair.winfo_children():
        widget.destroy()

    calculadora.pack_forget()
    frame_soma.pack()
    criar_label(frame_subtrair, f"Resultado\n {resultado}")
   
    tk.Button(
        frame_subtrair,
        text="VOLTAR",
        width=6,
        height=2,
        command=botao_voltar,
        font=("Segoe UI", 12, "bold"),
        bg=AZUL_BOTAO,
        fg=BRANCO,
        highlightbackground="#3b4261",
        highlightcolor="#6ea8fe",
        highlightthickness=2,
    ).pack(side="top", padx=10)

tk.Button(
    frame_botoes,
    text="-",
    width=5,
    height=2,
    command=menos,
    font=("Segoe UI", 12, "bold"),
    bg=AZUL_BOTAO,
    fg=BRANCO,
    highlightbackground="#3b4261",
    highlightcolor="#6ea8fe",
    highlightthickness=2,
).pack(side="left", padx=5)

def vezes():
    try:
        num1 = float(num1_entry.get().replace(",", "."))
        num2 = float(num2_entry.get().replace(",", ".")) 
        resultado = num1 * num2
        erro_letra.pack_forget()
    except ValueError:
        erro_letra.pack()
        return
    for widget in frame_multiplicar.winfo_children():
        widget.destroy()

    calculadora.pack_forget()
    frame_multiplicar.pack()
    criar_label(frame_multiplicar, f"Resultado\n {resultado}")
   
    tk.Button(
        frame_multiplicar,
        text="VOLTAR",
        width=6,
        height=2,
        command=botao_voltar,
        font=("Segoe UI", 12, "bold"),
        bg=AZUL_BOTAO,
        fg=BRANCO,
        highlightbackground="#3b4261",
        highlightcolor="#6ea8fe",
        highlightthickness=2,
    ).pack(side="top", padx=10)

tk.Button(
    frame_botoes,
    text="X",
    width=5,
    height=2,
    command=vezes,
    font=("Segoe UI", 12, "bold"),
    bg=AZUL_BOTAO,
    fg=BRANCO,
    highlightbackground="#3b4261",
    highlightcolor="#6ea8fe",
    highlightthickness=2,
).pack(side="left", padx=5)
        
def sobre():
    try:
        num1 = float(num1_entry.get().replace(",", "."))
        num2 = float(num2_entry.get().replace(",", ".")) 
        resultado = num1 / num2
        erro_letra.pack_forget()
    except ValueError:
        erro_letra.pack()
        return
    except ZeroDivisionError:
        erro_zero.pack()
    for widget in frame_dividir.winfo_children():
        widget.destroy()

    calculadora.pack_forget()
    frame_dividir.pack()
    criar_label(frame_dividir, f"Resultado\n {resultado}")
   
    tk.Button(
        frame_dividir,
        text="VOLTAR",
        width=6,
        height=2,
        command=botao_voltar,
        font=("Segoe UI", 12, "bold"),
        bg=AZUL_BOTAO,
        fg=BRANCO,
        highlightbackground="#3b4261",
        highlightcolor="#6ea8fe",
        highlightthickness=2,
    ).pack(side="top", padx=10)

tk.Button(
    frame_botoes,
    text="÷",
    width=5,
    height=2,
    command=sobre,
    font=("Segoe UI", 12, "bold"),
    bg=AZUL_BOTAO,
    fg=BRANCO,
    highlightbackground="#3b4261",
    highlightcolor="#6ea8fe",
    highlightthickness=2,
).pack(side="left", padx=5)
    
janela.mainloop()