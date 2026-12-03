from abc import ABC, abstractmethod


class Veiculo(ABC):
    @abstractmethod
    def acelerar(self):
        pass
 
    def frear(self):
        return f"O veiculo diminuiu a aceleração."


class Carro(Veiculo):
    def acelerar(self):
        return f"O veiculo {__class__.__name__} aumentou a aceleração. Não ande a cima de 80km/h."


class Moto(Veiculo):

    def acelerar(self):
        return f"O veiculo {__class__.__name__} aumentou a aceleração. Não ande a cima de 70km/h."


class Camiao(Veiculo):
    def acelerar(self):
        return f"O veiculo {__class__.__name__} aumentou a aceleração. Não ande a cima de 100km/h."
