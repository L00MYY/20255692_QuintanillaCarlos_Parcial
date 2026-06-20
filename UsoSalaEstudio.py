from Recurso import Recurso

class PrestamoLibro(Recurso):
    def __init__(self, identificador:str, horas_exceso:int, alumnosEnCola:int):
        super().__init__(identificador, horas_exceso)
        self.factor = alumnosEnCola

    def penalizacion(self)->float:
        multa = self.horas_exceso * self.factor
        return float(multa)