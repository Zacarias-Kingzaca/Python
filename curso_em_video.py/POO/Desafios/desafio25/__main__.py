from rich.console import Console
def limpar():
    console = Console()
    console.clear()
limpar()
from rich import print, inspect
from transportes import *
from rich.table import Table

def main():
    dist = 30
    viagem = [Moto(dist), Camiao(dist), Drone(dist)]
    """print(f"Frete de {type(entrega).__name__} em {dist}km  = {entrega.Calcular_frete()}")
    entrega = Drone(dist)"""

    tabela = Table(title="Tabela de fretes")
    tabela.add_column("Distância")
    tabela.add_column("Tipo")
    tabela.add_column("Frete")
    for v in viagem:
        tabela.add_row(f"{dist}Km", f"{type(v).__name__}", f"{v.Calcular_frete()}" )

    print(tabela)

if __name__ == "__main__":
    main()