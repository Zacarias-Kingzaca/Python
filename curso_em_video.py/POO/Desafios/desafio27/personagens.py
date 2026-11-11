from abc import ABC, abstractmethod
import random
from rich import inspect, print

class Personagens(ABC):
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
        self.golpes = []


    def atacar(self, alvo, forca = 100 ):
        if self.vida > 0 and alvo.vida > 0:
            golpe =  self.golpes[random.randrange(0, len(self.golpes))]

            print(f"[green] {self.nome} [/]({self.vida}) atacou [red] {alvo.nome} [/]({alvo.vida}) com um [bleu] {golpe} [/] de força {forca }")
            alvo.receber_dano(forca)

        else:
            print(f"O ataque {self.nome} -> {alvo.nome} não pode acontecer!")

    def receber_dano(self, dano):
        fator = random.randint(0, dano)
        self.vida = self.vida - fator
        if self.vida < 0:
            self.vida = 0
        print(f"{self.nome} recebeu [red] dano  de {fator}![/]")


    @abstractmethod
    def curar():
        pass


class Guerreiro(Personagens):

    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Soco", "Golpe de machado", "Pulo giratório"]


    def curar(self):
        fator = random.randint(0, 100)
        self.vida += fator
        print(f"[blue]{self.nome}[/] enrolou uma atadura nos ferimentos e [green] recuperou {fator} pontos  [/]de vida.")

    

class Mago(Personagens):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ["Bola de fogo", "Raio de luz", "Magia Estática"]
    
    
    def curar(self):
        fator = random.randint(0, 100)
        self.vida += fator
        print(f"[blue]{self.nome}[/] fez uma magía de cura e [green]recuperou {fator} pontos[/] de vida.")