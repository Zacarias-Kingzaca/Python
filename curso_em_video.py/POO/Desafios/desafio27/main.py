from personagens import *
from rich import inspect, print

def main():
    p1 = Guerreiro("Pikachu", 1000) 
    p2 = Mago("Guro", 1000)
    
    p1.atacar(p2)
    p2.atacar(p1)
    p1.curar()
    p2.curar()
    

if __name__ == "__main__":
    main()