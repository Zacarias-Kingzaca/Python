from rich.console import Console
from rich import print, inspect
from termostrato import *
def limpar():
    console = Console()
    console.clear()

def main():
    limpar()
    t = Termostrato()
    t.temperatura = 21
    print(f"A temperatura atual é de {t.ftemperatura}.")

if __name__ == "__main__":
    main()