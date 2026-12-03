from abc import ABC, abstractmethod
from math import pi

class Forma:

    @abstractmethod
    def area(self):
        pass


    @abstractmethod
    def perimetro(self):
        pass

class Quadrado(Forma):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado * self.lado

    def perimetro(self):
        return 4 * self.lado


class Retangulo(Forma):
    def __init__(self, comprimento, largura):
        self.coprimento = comprimento
        self.largura = largura


    def area(self):
        return self.coprimento * self.largura

    def perimetro(self):
        return self.coprimento + self.largura + self.coprimento + self.largura


class Circulo(Forma):
    def __init__(self, raio):
        self.raio = raio

    def area(self):
        return  pi * self.raio**2 

    def perimetro(self):
        return 2 * pi * self.raio
        
        