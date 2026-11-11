from abc import ABC,abstractmethod

class BebidaQuente(ABC):


    def preparar(self):
        print("==== Iniciando a preparação ====")
        self.ferver_agua()
        self.misturar()
        self.sevir()
        print("==== Bebida pronta ==== \n")

    def ferver_agua(self):
        print("1. Ferver água a 100 graus celsius.")

    @abstractmethod
    def misturar(self):
        pass

    @abstractmethod
    def sevir(self):
        pass

class Cafe(BebidaQuente):
    def misturar(self):
        print("2. Pasasando água pressurizada pelo pó de café moido.")

    def sevir(self):
        print("3. Servindo em xícara pequena.")


class cha(BebidaQuente):
    def misturar(self):
        print("2. Mergulhando o sachê de ervas na água.")

    def sevir(self):
        print("3. Servindo na caneca de porcelana com limão.")

class Leite(BebidaQuente):
    def misturar(self):
        print("2. Passando vapor perssurizada pelo bico do leite.")

    def sevir(self):
        print("3. Servindo na caneca grande, já com café.")




