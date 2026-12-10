from classesex28 import *

def main():
    t = Termostrato()
    try:
        t.temperatura = 18
    except Exception as e:
        print(f"Houve um problema: {e}")

    print(f"A temperatura atual é de {t.ftemperatura}")

    
if __name__ == "__main__":
    main()