from abc import ABC, abstractmethod
from rich import print

class Pagamento(ABC):
    def __init__(self, valor):
        self.valor = valor

    @abstractmethod
    def pagar(self):
        pass


class Cartao(Pagamento):
    def __init__(self, valor):
        super().__init__(valor)


    def pagar(self):
        taxa = 1000
        return f"O pagamento por cartão é [blue] {self.valor:.2f}kz[/] + taxa de [yellow] {taxa:.2f}Kz [/] total [green] {self.valor + taxa:.2f}Kz [green]"


class Transferencia(Pagamento):
    def __init__(self, valor):
        super().__init__(valor)


    def pagar(self):
        taxa = 1100
        return f"O pagamento por transferência é [blue] {self.valor:.2f}kz[/] + taxa de [yellow] {taxa:.2f}Kz [/] total [green] {self.valor + taxa:.2f}Kz [green]"  