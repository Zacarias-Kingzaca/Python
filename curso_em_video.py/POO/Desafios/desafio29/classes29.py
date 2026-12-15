from rich import print

class Diario:

    def __init__(self, senha_mestra = "Cev!@"):
        self.__segredos = []
        self.__senha = senha_mestra.strip()


    def escrever(self, msg):
        if isinstance(msg, str) and len(msg) > 0:
           self.__segredos.append(msg)

    def ler(self, senha = None):
        if senha != self.__senha:
            raise PermissionError("Senha inválida! Você não pode ler o meu Diário.")
        else:
            print(f"[green]Diário LIBERADO![/]")
            for segredo in self.__segredos:
                print(f"- {segredo}")
                 
    @property
    def senha(self):
        raise PermissionError(f"Ninguém tem permissão de ver a senha.")

    @senha.setter
    def senha(self, novasenha):
        pass