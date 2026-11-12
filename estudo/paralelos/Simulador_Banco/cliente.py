class Cliente:
    def __init__(self, nome, hora_chegada, tempo_atendimento):
        self.nome = nome
        self.hora_chegada = hora_chegada
        self.tempo_atendimento = tempo_atendimento
        self.tempo_espera = 0
