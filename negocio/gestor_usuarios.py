# D: el gestor recibe el almacenamiento desde fuera
class GestorUsuarios:
    def __init__(self, almacenamiento, notificador):
        self.almacenamiento = almacenamiento
        self.notificador = notificador

    def registrar(self, usuario):
        if self.buscar(usuario["nombre"]) is not None:
            return False
        self.almacenamiento.registrar(usuario)
        self.notificador.notificar("Se registro un usuario")
        return True

    def mostrar(self):
        return self.almacenamiento.mostrar()

    def buscar(self, nombre):
        return self.almacenamiento.buscar(nombre)

    def actualizar(self, nombre, datos):
        return self.almacenamiento.actualizar(nombre, datos)

    def eliminar(self, nombre):
        return self.almacenamiento.eliminar(nombre)
        