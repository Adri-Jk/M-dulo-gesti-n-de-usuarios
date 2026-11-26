from .almacenamientoUsuarios import AlmacenamientoUsuarios

# Decorator
class AlmacenamientoConRegistro(AlmacenamientoUsuarios):
    def __init__(self, almacenamiento):
        self.almacenamiento = almacenamiento
    
    def registrar(self, usuario):
        self.almacenamiento.registrar(usuario)
        print("[Registro] Se realizo almacenamiento")

    def mostrar(self):
        return self.almacenamiento.mostrar()

    def buscar(self, nombre):
        return self.almacenamiento.buscar(nombre)

    def actualizar(self, nombre, datos):
        return self.almacenamiento.actualizar(nombre, datos)

    def eliminar(self, nombre):
        return self.almacenamiento.eliminar(nombre)