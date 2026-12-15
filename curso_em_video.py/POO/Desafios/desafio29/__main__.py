from rich import print, inspect
from classes29 import *

def main():
    meudiario = Diario()
    meudiario.escrever("Essa é a primeira mensagem")
    meudiario.escrever("Estou estudando python")
    try:
        meudiario.ler('Cev!@')
    except Exception as e :
        print(f"[red]ERRO: {e}")



    #inspect(d, private=True, methods=True)


if __name__ == "__main__":
    main()