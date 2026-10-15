from os import system
from abc import ABC, abstractmethod
system("cls")

class Cafeteria(ABC):
    def preparar(self):
        pass

    def ferver_agua(self):
        return "1 . Fervendo água a 100 gruas celsius."


    @abstractmethod
    def misturar(self):
        pass

    @abstractmethod
    def servir(self):
        pass

class Cafe(Cafeteria):
    def misturar(self):
        return "2 . Passando a água pressurizada pelo pó de café moido."

    def servir(self):
        return "3 . Servindo em Xícara pequena."

    def preparar(self):
        return f"---- Iniciando o preparo----\n{self.ferver_agua()}\n{self.misturar()}\n{self.servir()}\n----Bebida Pronta----"

class Leite(Cafeteria):
    def misturar(self):
        return "2 . Passando o vapor pressurizada pelo bico do leite."

    def servir(self):
        return "3 . Servindo na caneca grande, já com café."

    def preparar(self):
        return f"---- Iniciando o preparo----\n{self.ferver_agua()}\n{self.misturar()}\n{self.servir()}\n----Bebida Pronta----"


class Cha(Cafeteria):
    def misturar(self):
        return "2 . Mergulhando o sachê de ervas na água."

    def servir(self):
        return "3 . Servindo com canela na porcelana com limão."

    def preparar(self):
        return f"---- Iniciando o preparo----\n{self.ferver_agua()}\n{self.misturar()}\n{self.servir()}\n----Bebida pronta----"


bebida = Leite()
print(bebida.preparar())
