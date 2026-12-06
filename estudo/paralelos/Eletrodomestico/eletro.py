from rich import print
from abc import ABC, abstractmethod

class Eletrodomestico(ABC):
    @abstractmethod
    def ligar(self):
       pass
        
    @abstractmethod
    def consumo(self):
        pass


class Frigorifico(Eletrodomestico):

    def ligar(self):
        return f"O eletrodoméstico [green] {__class__.__name__}[/] está ligado."

    def consumo(self):
        return f"O [green]{__class__.__name__}[/] consome 20 zas/h"


class Microndas(Eletrodomestico):

    def ligar(self):
        return f"O eletrodoméstico [green] {__class__.__name__}[/] está ligado."

    def consumo(self):
        return f"O [green]{__class__.__name__}[/] consome 30 zas/h"


class Tv(Eletrodomestico):

    def ligar(self):
        return f"O eletrodoméstico [green] {__class__.__name__}[/] está ligado."

    def consumo(self):
        return f"O [green]{__class__.__name__}[/] consome 40 zas/h"