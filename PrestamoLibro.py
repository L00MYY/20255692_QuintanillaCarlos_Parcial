from Recurso import *

class PrestamoLibro(Recurso):
    def __init__(self, identificador, horas_exceso):
        super().__init__(identificador, horas_exceso)
    
    def penalizacion(self)->float:
        dias = self.horas_exceso/24
        if dias >=1:
            multa += 2.50
        return multa