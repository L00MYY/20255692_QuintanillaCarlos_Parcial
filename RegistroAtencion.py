from Recurso import Recurso
from Biblotecario import Biblotecario
import UsoSalaEstudio

class RegistroAtencion:
    def __init__(self, codigo:str, carnetAlumno:str, nombreBiblotecario:str, codigoBiblotecario:str):
        self.codigo = codigo
        self.carnetAlumno = carnetAlumno
        self.__recursos:list[Recurso] = []
        self.biblotecario = Biblotecario(nombreBiblotecario, codigoBiblotecario)
        self._estado = "ATENCION EN PROCESO"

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
    def promedioMultas(self) ->float:
        sumaMultas = 0
        totalMultas = 0
        for rec in self.__recursos:
            sumaMultas += rec.penalizacion()
            if rec.penalizacion() !=0:
                totalMultas +=1
        promMultas = sumaMultas/totalMultas
        return promMultas
    
    # solo si es sala de estudio
    def cantAlumnosEspera(self, recurso:Recurso) -> int:
        if isinstance(recurso, UsoSalaEstudio):
            return recurso.factor
        else:
            return 0
        
    def calcularMultas(self):
        for rec in self.__recursos:
            rec.penalizacion()
            self.cantAlumnosEspera(rec)
        if self.promedioMultas() > 15.00 or "AUX" in (self.biblotecario.codigo_empleado) and self.cantAlumnosEspera(rec) > 10:
            self._estado = "CUENTA SUSPENDIDA"

    
