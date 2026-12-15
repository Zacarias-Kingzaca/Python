from diario import *
from rich.console import Console
from rich import print, inspect
def limpar():
    console = Console()
    console.clear()

def main():
    limpar()
    meudiario = Diario()
    meudiario.escrever("Primeira mensagem")
    meudiario.escrever("Você é uma pessoas simpática")
    try:
        meudiario.ler("Cve@")
        meudiario.trocarsenha("Cve@", "A3@$%gA")
    except Exception as e:
        print(f"[red]ERRO: {e}[/]")

if __name__ == "__main__":
    main()