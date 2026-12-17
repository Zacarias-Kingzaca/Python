from classes30 import *

def main():
    c = Credencial()
    c.senha = input("Digite a sua senha: ")
    print(c.senha)
    c.validar("Cev!@")

if __name__ == "__main__":
    main()