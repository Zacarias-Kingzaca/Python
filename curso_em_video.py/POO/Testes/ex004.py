from os import system
system("cls")
from rich import print
from rich.panel import Panel

class Jogador:
    #Atributo de classe
    games = []
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick

    def add_favoritos(self, jogo):
        self.games.append(jogo)

    def ficha(self):
        conteudo = f"Nome real: {self.nome}\n"
        if self.games:
            conteudo += "Jogos Favoritos:\n"
            for i in self.games:
                conteudo += f"[blue]:video_game: {i} [/] \n"
        print(Panel(conteudo, title=f"Jogador <{self.nick}>", width=50))
        self.games.clear()

j1 = Jogador("Zacarias", "King zaca")
j1.add_favoritos("Fortnite")
j1.add_favoritos("Sonic")
j1.ficha()

j2 = Jogador("Lian", "Lian01")
j2.add_favoritos("God of war")
j2.add_favoritos("Fortnite")
j2.add_favoritos("Sonic")
j2.ficha()