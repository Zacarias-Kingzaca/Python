from os import system
from rich import print
from rich.panel import Panel
system("cls")

class ControlRemoto: 
    canal_min:int = 1
    canal_max:int = 6
    volume_min:int = 1
    volume_max:int = 5

    def __init__(self, canal = 1, volume = 1):
        self.canal_atual =canal
        self.volume_atual= volume
        self.ligado = False

    def liga_desliga(self):
        self.ligado = not self.ligado

    def canal_mais(self):
        if self.ligado:
            if self.canal_atual == ControlRemoto.canal_max:
                self.canal_atual = ControlRemoto.canal_min
            else:

                self.canal_atual += 1

    def canal_menos(self):
        if self.ligado:
            if self.canal_atual == ControlRemoto.canal_min:
                self.canal_atual = ControlRemoto.canal_max
            else:
                self.canal_atual -= 1

    def volume_mais(self): 
        if self.ligado:
            if self.volume_atual != ControlRemoto.volume_max:
                self.volume_atual += 1

    def volume_menos(self):
        if self.ligado:
            if self.volume_atual != ControlRemoto.volume_min:
                self.volume_atual -= 1

    def mostrar_tv(self):
        conteudo = ""
        if not self.ligado:
            conteudo = f":prohibited: [red]A tv está desligada[/]"
        else:
            conteudo = f"CANAL = "
            for canal in range(ControlRemoto.canal_min, ControlRemoto.canal_max + 1):
                if canal == self.canal_atual:
                     conteudo += f"[yellow on yellow] {canal} [/]"
                else:
                    conteudo += f" {canal}"

            conteudo += f"\n\nVOLUME = "
            for volume in range(ControlRemoto.volume_min, ControlRemoto.volume_max + 1):
                if volume <= self.volume_atual:
                    conteudo += "[black on cyan] [/]"
                else:
                    conteudo += " [black on white] [/]"

        tv = Panel(conteudo, title="[ TV ]", width=30)
        print(tv)

c = ControlRemoto()
while True:
    c.mostrar_tv() 
    comando = str(input(f" < CN {c.canal_atual} >   - VOL {c.volume_atual} +  "))
    match comando:
        case '0':
            break 
        case '@':
            c.liga_desliga()
        case '>':
            c.canal_mais()
        case '<':
            c.canal_menos()
        case '-':
            c.volume_menos()
        case '+':
            c.volume_mais()
    print("\n" * 10)
            