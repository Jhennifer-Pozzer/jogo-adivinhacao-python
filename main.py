import tkinter as tk
import random

# Gerar número aleatório
numero = random.randint(1, 10)
tentativas = 0

def verificar():
    global tentativas
    tentativas += 1

    try:
        palpite = int(entrada.get())

        if palpite == numero:
            resultado.config(text=f"Parabéns!! Você acertou em {tentativas} tentativas!")
        elif palpite < numero:
            resultado.config(text="Tente um número maior!")
        else:
            resultado.config(text="Tente um número menor!")

    except:
        resultado.config(text=" Digite um número válido!")

def reiniciar():
    global numero, tentativas
    numero = random.randint(1, 10)
    tentativas = 0
    resultado.config(text="Novo jogo iniciado!")
    entrada.delete(0, tk.END)

# Criando janela
janela = tk.Tk()
janela.title("Jogo de Adivinhação")
janela.geometry("300x200")

# Interface
tk.Label(janela, text="Adivinhe o número (1 a 10)").pack(pady=10)

entrada = tk.Entry(janela)
entrada.pack()

tk.Button(janela, text="Verificar", command=verificar).pack(pady=5)
tk.Button(janela, text="Reiniciar", command=reiniciar).pack()

resultado = tk.Label(janela, text="")
resultado.pack(pady=10)

# Rodar programa
janela.mainloop()
