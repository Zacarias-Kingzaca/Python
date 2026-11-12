from ex009 import Avaliacao
from rich import print, inspect

def main():
    av1 = Avaliacao("Pedro", "Matemática", 9)
    av1.set_nota(10)
    print(f"{av1.nome} teve {av1.get_nota()} valor na disciplina de {av1.disciplina}")
    #inspect(av1, private=True)

if __name__ == "__main__":
    main()