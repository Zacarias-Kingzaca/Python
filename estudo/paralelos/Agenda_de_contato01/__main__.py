def limpar_tela():
    console = Console()
    console.clear()
from rich.console import Console
limpar_tela()
from rich import print
from rich.panel import Panel
from op import op
from agenda import *
from contato import *

c1 = Contato("zaca", "93736382", "zaca@gmail.com")
minha_agenda = Agenda()
minha_agenda.remover("zaca")
