def limpar_tela():
    console = Console()
    console.clear()
from rich.console import Console
limpar_tela()
from rich import print
from rich.panel import Panel
from op import op
from adicionar import adicionar_contato


def main():

     while True:   
            conteudo = """[bold green]   
                [ 1 ] Adicionar contato
                [ 2 ] Lista Contato
                [ 3 ] Remover contato
                [ 4 ] sair

                [/]
        """
            print(Panel(conteudo,title="[bold]AGENDA MASTER[/]", width=60, border_style="green"))

            escolha = input("Escolha sua opção: ")

            match escolha:
                case "1":
                      limpar_tela()
                      adicionar_contato()
                      op()
                case "2":
                      limpar_tela()
                      op()
                case "3":
                      limpar_tela()
                      op()
                case  "4":
                      limpar_tela()
                      op()
                case _:
                      limpar_tela()
                      print("[red]Opção errada...[/]")
                      op()
                


if  __name__ == "__main__":
    main()