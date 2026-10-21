def limpar_tela():
    console = Console()
    console.clear()
from rich.console import Console
limpar_tela()
from rich import print
from rich.panel import Panel
from op import op
from adicionar import adicionar_contato

agenda = []

try:
     with open("agenda.txt", 'r', encoding="utf-8") as f:
          for linha in f:
               linha = linha.strip()
               if not linha:
                    continue
               partes = linha.split(";")
               if len(partes) != 3:
                    print(f"Aviso: linha ignorada por estar mal formatada -> {linha}") 
                    continue
               nome, tel, email  = partes
               agenda.append({"nome": nome, "telefone": tel, "e-mail": email })
except FileNotFoundError:
     pass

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
                      adicionar_contato(agenda)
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