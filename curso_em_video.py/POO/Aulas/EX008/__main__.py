from EX008 import  ContaBancaria 

def main():
    c1 = ContaBancaria(id=111, nome="Maria", saldo=5_000)
    c1.depositar(500)
    c1._titular = "José"
    c1._ContaBancaria__saldo = 0
    print(c1)
if __name__ == ("__main__"):
    main()
    