from rich.console import Console
from biblioteca import*
def limpar():
    console = Console()
    console.clear()
limpar()

def main():
    print("+"*30)
    print(f"{"ÁREA DE LIVROS":^30}")
    print("+"*30)
    livro = Livro("Tudo na vida é uma escolha", "Zacarias Eduardo João", 2027, 6)
    livro.emprestar()
    livro.ler()
    livro.emprestar()
    livro.devolver()
    livro.emprestar()

    print()

    print("="*30)
    print(f"{"ÁREA DE REVISTAS":^30}")
    print("="*30)
    revista = Revista("A vida em Angola", "Zacarias Eduardo João", 2027, "Limitada")
    revista.emprestar()
    revista.ler()
    revista.emprestar()

    print()

    print("-"*30)
    print(f"{"ÁREA DE JORNAIS":^30}")
    print("-"*30)
    jornal = Jornal("Jornal do dia",  "Zacarias Eduardo João", 2027)
    jornal.emprestar()
    jornal.ler()
    jornal.emprestar()
    jornal.devolver()
  
    
if __name__ == "__main__":
    main()