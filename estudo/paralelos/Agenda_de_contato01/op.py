from rich.console import Console
def limpar_tela():
    console = Console()
    console.clear()
limpar_tela()
from rich import print
from os import system

def op():   
    while True:
        op = input("Desejas voltar para o menu principla [ Sim(S) / Não(N) ]: ").strip().upper()
        if op in ["SIM", "S"]:
            limpar_tela()
            break
        elif op in ["Não", "N"]:
            limpar_tela()
            exit()
        else:
            limpar_tela()
            print("\033[red] Erro digite apenas [Sim(s)/Não(n)][/]")