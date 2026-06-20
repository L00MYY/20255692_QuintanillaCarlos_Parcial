from Recurso import Recurso
from Biblotecario import Biblotecario

class RegistroAtencion:
    def __init__(self, codigo:str, carnetAlumno:str, nombreBiblotecario:str, codigoBiblotecario:str):
        self.codigo = codigo
        self.carnetAlumno = carnetAlumno
        self.__recursos:list[Recurso] = []
        self.biblotecario = Biblotecario(nombreBiblotecario, codigoBiblotecario)

    @property
    def recursos(self):
        return tuple(self.__recursos)
    
    def agregarRecurso(self, recurso:Recurso):
        cant_recursos_actual = len(self.__recursos)
        cant_recursos_nueva = cant_recursos_actual +1

        if cant_recursos_nueva >=4:
            raise ValueError("Límite de recursos por atencion alcanzado")
        else:
            self.__recursos.append(recurso)

    def calcularMultas(self):
        for rec in self.__recursos:
            rec.penalizacion()