from os import system
system("cls")

alunos = []

def adicinar_aluno():
    print("----Adicionar Aluno----")
    nome = input("Nome: ")
    id  = int(input("Nº: "))
    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))
    n3 = float(input("Nota 3: "))
    for aluno in alunos:
        if aluno['ID'] == id:
            print(f"O ID {id} já está sendo utilizado.")
            break
    else:
        alunos.append({
            'Nome': nome,
            'ID': id,
            'Nota 1': n1,
            'Nota 2': n2,
            'Nota 3': n3 ,
            'Média': ((n1 + n2+ n3) / 3),
            })


def remover_aluno(nome, id):
    print("----Remover aluno----")
    for aluno in alunos:
            if aluno['Nome'].lower() == nome.lower() and aluno['ID'] == id:
                alunos.remove(aluno)
                print("Aluno removido com sucesso!")
                break
    else:
        print("Aluno não encontrado...")


def mostrar_alunos():
    system('cls')
    print("="*40)
    print(f"{"Lista de Alunos":^40}")
    print("="*40)
    for aluno in alunos:
        print("--------------------")
        for chave, valor in aluno.items():
            print(f"{chave}: {valor} ")


def aprovados():
    encontrou = False
    print("="*40)
    print(f"{"Lista de Alunos aprovados":^40}")
    print("="*40)
    for aluno in alunos:
        if aluno['Média'] >= 7:
            for chave, valor  in aluno.items(): 
                print(f"{chave}: {valor} ")
                encontrou = True
    if not encontrou == True:
        print("Nenhum aluno encontrado.")
    print("--------------------")
    
def reprovados():
    encontrou = False
    print("="*40)
    print(f"{"Lista de Alunos reprovados":^40}")
    print("="*40)
    for aluno in alunos:
        if aluno['Média'] < 7:
            for chave, valor  in aluno.items(): 
                print(f"{chave}: {valor} ")
                encontrou = True
    if not encontrou:
        print("Nenhum aluno encontrado.")
    print("--------------------")


while True:
    print("\n"*3)
    print("----BEM VINDO ADMIN----")
    print()
    print("[ 1 ] - Adicionar aluno")
    print("[ 2 ] - Remover aluno")
    print("[ 3 ] - Listar Alunos") 
    print("[ 4 ] - Listas alunos aprovados")
    print("[ 5 ] - Listas alunos reprovados")
    op = input("Escolha: ")

    if op == "1":
        adicinar_aluno()
    elif op == "2":
        nome = input("Nome: ")
        id = int(input("Id: "))
        remover_aluno(nome, id)
    elif op == "3":
        mostrar_alunos()
    elif op == "4":
            aprovados()
    elif op == "5":
            reprovados()
    else:
        break
