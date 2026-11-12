from banco import Banco
from cliente import Cliente
from rich.console import Console
def limpar():
    console = Console()
    console.clear()
limpar()

banco = Banco()
banco.adicionar_cliente(Cliente("Ana", 0, 10))
banco.adicionar_cliente(Cliente("Bruno", 2, 8))
banco.adicionar_cliente(Cliente("Carla", 5, 5))

banco.simular()