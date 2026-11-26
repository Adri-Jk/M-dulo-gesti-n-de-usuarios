from abc import ABC, abstractmethod

# I: interfaces separadas según las operaciones
class Consultable(ABC):
    @abstractmethod
    def mostrar(self):
        pass

    @abstractmethod
    def buscar(self, nombre):
        pass

class Modificable(ABC):
    @abstractmethod
    def registrar(self, usuario):
        pass

    @abstractmethod
    def actualizar(self, nombre, datos):
        pass

    @abstractmethod
    def eliminar(self, nombre):
        pass

class AlmacenamientoUsuarios(Consultable, Modificable):
    pass

