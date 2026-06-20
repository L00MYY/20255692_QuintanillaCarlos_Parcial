from abc import ABC, abstractmethod

class Recurso(ABC):
    def __init__(self, identificador:str,horas_exceso:int):
        self.identificador = identificador
        self.horas_exceso = horas_exceso

    @abstractmethod
    def penalizacion(self):
        pass
