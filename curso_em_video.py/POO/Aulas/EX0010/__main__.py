from ex010 import Avaliacao
from rich import print, inspect

def main():
    av1 = Avaliacao("Pedro", "Matemática")
    av1.nota = -3.5
    print(f"{av1.nome} teve {av1.nota} valor na disciplina de {av1.disciplina}")
    #inspect(av1, private=True)

if __name__ == "__main__":
    main() 