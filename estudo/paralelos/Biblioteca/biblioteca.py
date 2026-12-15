from abc import ABC, abstractmethod
from rich import print

class Publicacao(ABC):
    def __init__(self, titulo, autor, ano, disponivel=True):
        self._titulo = titulo
        self._autor = autor
        self._ano = ano
        self._disponivel = disponivel

    @property
    def titulo(self):
        return self._titulo

    @property
    def autor(self):
        return self._autor
    
    @property
    def ano(self):
        return self._ano

    @property
    def disponivel(self):
        return self._disponivel
            

    @abstractmethod
    def ler(self):
        pass

    def emprestar(self):
        if self._disponivel:
            self._disponivel = False
            print(f"[green]Artigo {self.titulo} emprestado com sucesso![/]")
        else:
            print(f"[yellow]O Artigo {self.titulo} encontra-se emprestado.[/] ")


    def devolver(self):
        self._disponivel =  True
        print(f"[blue]O Artigo {self.titulo} já se econtra disponivel.[/]")

class Livro(Publicacao):
    def __init__(self, titulo, autor, ano, num_pagina ):
        super().__init__( titulo, autor, ano)
        self._num_paginas = num_pagina

    @property
    def paginas(self):
        return self._num_paginas
    
    def ler(self):
        print(f"[dark_blue] Lendo O livro {self.titulo} escrito por [white] {self.autor} [/] - Página 1 de {self.paginas}... [/]")

    def emprestar(self):
        return super().emprestar()

    def devolver(self):
        return super().devolver()
    
class Revista(Publicacao):
    def __init__(self, titulo, autor, ano, edicao):
        super().__init__(titulo, autor, ano)
        self._edicao = edicao

    @property
    def edicao(self):
        return self._edicao

    def ler(self):
        print(f"[dark_blue] Lendo a Revista {self.titulo} - Edicão {self.edicao}... [/]")

    def emprestar(self):
        return super().emprestar()

    def devolver(self):
        return super().devolver()
    
class Jornal(Publicacao):
    def __init__(self, titulo, autor, ano,):
        super().__init__(titulo, autor, ano,)

    def ler(self):
        print(f"[dark_blue] Lendo O Jornal {self.titulo} - Ano  {self.ano}... [/]")

    def emprestar(self):
        return super().emprestar()

    def devolver(self):
        return super().devolver()