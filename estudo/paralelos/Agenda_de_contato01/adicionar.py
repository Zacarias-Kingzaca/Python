from rich import print

def adicionar_contato(agenda):
    print("="*40)
    print(f"{"ADICIONAR NOVO CONTATO":^40}")
    print("="*40)

    try:
        nome = input("Nome: ").strip()
        telefone = int(input("Telefone: ").strip())

        for c in agenda:
            if c['telefone'] == telefone:
                print("[red]Número de telefone já existente.")
                return
        email = input("E-mail: ").strip()
        agenda.append({"nome": nome, "telefone": telefone, "email": email })

        with open("agenda.txt", "w", encoding="utf-8") as f:
            for c in agenda:
                f.write(f"{c["nome"]}; {c["telefone"]}; {c["email"]}\n")
        print("Salvo!")


    except:
        print("[red]Ocorreu um erro ao adicionar contato.[/]")