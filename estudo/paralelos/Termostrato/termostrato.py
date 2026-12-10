class Termostrato:
    def __init__(self, temperatura="24"):
        self.__temperatura = temperatura
        self.ftemperatura = f"{temperatura} ºC"

    @property
    def _Termostrato__temperatura(self):
        return self.__temperatura

    @_Termostrato__temperatura.setter
    def temperatura(self, temperatura):
        self.__temperatura = temperatura