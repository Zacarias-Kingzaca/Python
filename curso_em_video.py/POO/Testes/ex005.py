from os import system
system("cls")
from rich import print

class Caneata:
    destampada = False 
    def __init__(self, cor):
        self.cor = cor

    def destampar(self):
        self.destampada = True

    def escrever(self, frase):
        if self.cor.lower() == "Azul".lower():
            if self.destampada:
                print(f"[blue]{frase}[/]")
            else:
                print("A [blue] caneta [/] está tampada...")
        elif self.cor.lower() == "Vermelha".lower():
            if self.destampada:
                print(f"[red]{frase}[/]")
            else:
                print("A [red] caneta [/] está tampada...")
        elif self.cor.lower() == "Verde".lower():
            if self.destampada:
                print(f"[green]{frase}[/]")
            else:
                print("A [green] caneta [/] está tampada...")
        else:
            print("Você tentou escrever com uma cor não desponivel...")
        

c1 = Caneata("vermelha")
c1.destampar()
c1.escrever('ola')

c2 = Caneata("verdeee")
c2.destampar()
c2.escrever('ola')

