from funcionarios import *
from rich import inspect
from rich.console import Console
def limpar():
    console = Console()
    console.clear()
limpar()

def main():
    f1 = FuncionarioMensalista("José da Silva", 8500)
    f1.calcular_salario()
    f1.analiar_salrio()

    f2 = FuncionarioHorista("Maria de Souza", 25,  250)
    f2.calcular_salario()
    f2.analiar_salrio()

if __name__ == '__main__':
    main()