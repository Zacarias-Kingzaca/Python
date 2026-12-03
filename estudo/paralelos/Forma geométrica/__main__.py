from formas import *

def main():

    print("="*40)
    print(f"{"FORMAS GEOMÉTRICAS":^40}")
    print("="*40)

    f1 = Quadrado(4)
    f2 = Retangulo(2, 4)
    f3 = Circulo(2)
    formas = [f1, f2, f3]

    for forma in formas:
        print(f"Figura: {forma.__class__.__name__}")
        print(f"Área: {forma.area()} cm^2")
        print(f"Perimetro: {forma.perimetro()} cm")
        print("="*30)

    
if __name__ == "__main__":
    main()