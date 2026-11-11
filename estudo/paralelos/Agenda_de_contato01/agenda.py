from rich import print
class Agenda:
    def __init__(self):
        self.contatos = []


    def adicionar_contato(self, contato):

        print("===============================")
        print("       ADICIONAR CONTATO")
        print("===============================")

        try:
            self.contatos.append(contato)
            with open("agenda.txt", "a", encoding="utf-8") as a:
                a.write(f"{contato.nome} | {contato.numero} | {contato.email}\n")
            print(f"[green] Contato salvo! [/]")
        except:
            print("[red] Erro ao adicionar contato... [/]")
            

    def listar_contato(self):

        print("===============================")
        print("    LISTAR TODOS OS CONTATO")
        print("===============================")

        try:   
            with open("agenda.txt", "r", encoding="utf-8") as a:
                for linha in a: 
                    linha = linha.strip()
                    if linha == "":
                        continue
                    partes = linha.split("|")

                    if len(partes) != 3:
                        continue

                    nome, numero, email = partes
                    print(f"{nome.strip()} | {numero.strip()} | {email.strip()}")
        except: 
            print("[red] Erro ao tentar listar os contatos [/]")
                
                    

    def buscar(self, dado):

        print("===============================")
        print("   BUSCAR CONTATO POR NOME")
        print("===============================")
           
        achou = False
        try:
            with open("agenda.txt", "r", encoding="utf-8") as a:
                for linha in a:
                    linha = linha.strip()
                    if linha == "":
                        continue
                    partes = linha.split("|")
                    if len(partes) != 3:
                        continue
                    nome, numero, email = partes
                    nome = nome.strip()
                    if nome.lower() == dado.lower().strip():
                        print(f"{nome} | {numero} | {email}")
                        achou = True 
                if not achou:
                     print("Contato não encontrado...")
                    
        except:
            print("[red] Erro ao tentar buscar o contato... [/]")
    

    def editar(self, dado):

        print("===============================")
        print("       EDITAR CONTATO")
        print("===============================")

        try:
            with open("agenda.txt", "r", encoding="utf-8") as a:

                achou = False
                novalista = []

                for linha in a:
                    partes = linha.strip().split("|")
                    if linha == "" or len(partes) != 3:
                        novalista.append(linha)
                        continue
                    nome, numero, email = partes
                    nome = nome.strip()
                    novalista.append(linha)

                    if nome.lower() == dado.lower().strip():
                        novalista.remove(linha)
                        achou = True
                        print(f"{nome} | {numero} | {email}")
                        nome = input("Novo nome: ")
                        numero = input("novo número: ")
                        email = input("novo email: ") 
                        novalista.append(f"{nome} | {numero} | {email}\n")
                        print("[green] Contato editado! [/]")
                if not achou:
                    print("Contato não encontrado...")
                
                with open("agenda.txt", "w", encoding="utf-8") as a:
                        a.writelines(novalista)       
        except:
            print("[red] Erro ao tentar buscar o contato... [/]")


    def remover(self, dado ):
        print("===============================")
        print("       REMOVER CONTATO")
        print("===============================")

        try:
            with open("agenda.txt", "r", encoding="utf-8") as a:
                achou = False
                novalista = []

                for linha in a:
                    partes = linha.strip().split("|")
                    if linha == "" or len(partes) != 3:
                        novalista.append(linha)
                        continue
                    novalista.append(linha)
                    nome, numero, email = partes
                    nome = nome.strip()
                    if nome.lower() == dado.lower().strip():
                        achou = True
                        novalista.remove(linha)
                        print("[green] Contato removido! [/]")

                if not achou:
                        print("Contato não encontrado...")

            with open("agenda.txt", "w", encoding="utf-8") as a:
                a.writelines(novalista)       
        except:
            print("[red] Erro ao tentar buscar o contato... [/]")

                