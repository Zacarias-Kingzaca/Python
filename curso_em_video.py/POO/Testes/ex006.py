from os import system
system("cls")
from abc import ABC, abstractmethod
import math

class Poligono(ABC):
    def __init__(self, qtd_lados):
        self.qtd_lados = qtd_lados

    @abstractmethod
    def calcular_perimento(self):
        pass

    @abstractmethod
    def calcular_area(self):
        pass

class Quadrado(Poligono):
    def __init__(self, lado):
        super().__init__(qtd_lados = 4)
        self.lado = lado

    def calcular_perimento(self):
        return self.qtd_lados  * self.lado

    def calcular_area(self):
        return self.lado * self.lado

class Circulo(Poligono):
    def __init__(self,  raio):
        super().__init__(qtd_lados = 0)
        self.raio = raio

    def calcular_perimento(self):
        return  2 * math.pi * self.raio

    def calcular_area(self):
        return math.pi * (self.raio * self.raio)

p1 = Circulo(20)
print(f"Perimetro = {p1.calcular_perimento():.1f}")
print(f"Área = {p1.calcular_area():.1f}")