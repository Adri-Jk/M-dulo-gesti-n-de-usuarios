from abc import ABC, abstractmethod

# Observer
class Observador(ABC):
    @abstractmethod
    def actualizar(self, mensaje):
        pass

class ObservadorConsola(Observador):
    def actualizar(self, mensaje):
        print("[Notificación]", mensaje)

class Notificador:
    def __init__(self):
        self.observadores = []
    
    def agregar_observador(self, observador):
        self.observadores.append(observador)

    def notificar(self, mensaje):
        for observador in self.observadores:
            observador.actualizar(mensaje)

