from caixa import Caixa
from cliente import Cliente

class  Banco:
    def __init__(self):
        self.caixas = [Caixa(1), Caixa(2)]
        self.clientes = []


    def adicionar_cliente(self, cliente):
        self.clientes.append(cliente)


    def simular(self):
        fila = sorted(self.clientes, key=lambda c: c.hora_chegada)

        for cliente in fila:
            caixa_escolhido = min(self.caixas, key=lambda c: c.livre_em)

            inicio = max(cliente.hora_chegada, caixa_escolhido.livre_em)
            cliente.tempo_espera = inicio - cliente.hora_chegada

            fim = inicio + cliente.tempo_atendimento
            caixa_escolhido.livre_em = fim
            caixa_escolhido.tempo_total_trabalho += cliente.tempo_atendimento

            print(f"{cliente.nome} -> Caixa {caixa_escolhido.id} | Chegou {cliente.hora_chegada} | Esperou {cliente.tempo_espera} | Atendido até: {fim}")

        media_espera = sum(c.tempo_espera for c in fila) / len(fila) if fila else 0
        print(f"\nTempo médio de espera: {media_espera:.2f}")
        for caixa in self.caixas:
            print(f"caixa {caixa.id} trabalhou: {caixa.tempo_total_trabalho} min")
        