from rich.console import Console
from rich import print, inspect
from termostrato import *
def limpar():
    console = Console()
    console.clear()

def main():
    limpar()
    t = Termostrato()
    inspect(t, private=True, methods=True)

if __name__ == "__main__":
    main()