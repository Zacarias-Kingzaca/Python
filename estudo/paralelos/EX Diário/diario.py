from rich import print

class Diario:
    def __init__(self, senha="Cve@"):
        self.__segredos = []
        self.__senha = senha.strip()


    def escrever(self, msg):
        if isinstance(msg, str) and len(msg) > 0:
            self.__segredos.append(msg)

    def ler(self, senha=None):
        if senha != self.__senha:
            raise PermissionError("Senha inválida! Você não pode ler o meu Diário.")
        else:
            print("[green]Diário LIBERADO![/]")
            for segredo in self.__segredos:
                print(f"- {segredo}")            

    @property
    def senha(self):
        return self.__senha
    

    def trocarsenha(self, antigasenha, novasenha):
        if antigasenha.strip() == self.__senha:
            self.__senha == novasenha 
            print("[green]Senha trocada com sucesso!.[/]")
        else:
            print("[red]Senha incorreta.[/]")