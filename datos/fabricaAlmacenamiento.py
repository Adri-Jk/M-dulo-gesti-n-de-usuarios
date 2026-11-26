from abc import ABC, abstractmethod
from .almacenamientoLista import AlmacenamientoLista
from .almacenamientoArchivo import AlmacenamientoArchivo

# Factory method
class FabricaAlmacenamiento(ABC):
    @abstractmethod
    def crear_almacenamiento(self):
        pass

class FabricaLista(FabricaAlmacenamiento):
    def crear_almacenamiento(self):
        return AlmacenamientoLista()

class FabricaArchivo(FabricaAlmacenamiento):
    def crear_almacenamiento(self):
        return AlmacenamientoArchivo()