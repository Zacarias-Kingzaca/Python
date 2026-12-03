from pagamento import *
from rich.console import Console

def limpar():
    console = Console()
    console.clear()
limpar()

pagamento = Transferencia(2000)
print(pagamento.pagar())
