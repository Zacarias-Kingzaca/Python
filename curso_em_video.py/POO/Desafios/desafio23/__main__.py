from poligano import Quadrado, Circulo
from rich import print


def main():
    q = Quadrado(20)
    print(f"Um quadrado de lado {q.lado} tem um perimetro de {q.perimetro()}cm")
    print(f"Um quadrado de lado {q.lado} tem uma área de {q.area()}cm2")

    c = Circulo(12)
    print(f"Um circulo de raio {c.raio}cm tem um perimetro de {c.perimetro():.1f}cm")
    print(f"Um circulo de raio {c.raio}cm tem área de {c.area():.1f}cm2")

if __name__ == "__main__":
    main()