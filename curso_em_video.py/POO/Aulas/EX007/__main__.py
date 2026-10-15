from os import system
system("cls")
from rich import inspect
from classes import Aluno, Professor, Funcionario

def main():

    a1 = Aluno("José", 17, "Informática", "T01")
    a1.fazer_aniversario()
    a1.fazer_matricula()
    #inspect(a1)

    p1 = Professor("Samuel", 37, "Biologia", "Mestrado")
    p1.fazer_aniversario()
    p1.dar_aula()
    #inspect(p1)

    f1 = Funcionario("Claudia", 28, "Secretária", "Secretaria")
    f1.fazer_aniversario()
    f1.bater_ponto()
    #inspect(f1) 

    a1.estudar()
    p1.estudar()
    f1.estudar()

if __name__ == "__main__":
    main()