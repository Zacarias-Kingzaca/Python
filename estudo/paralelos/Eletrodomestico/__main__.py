from rich.console import Console
def limpar():
    console = Console()
    console.clear()
limpar()
from eletro import *

eletrodomestico = Tv()
print(eletrodomestico.ligar())
print(eletrodomestico.consumo())