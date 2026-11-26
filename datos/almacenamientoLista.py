from .almacenamientoUsuarios import AlmacenamientoUsuarios

# Primera implementación del almacenamiento
class AlmacenamientoLista(AlmacenamientoUsuarios):
    def __init__(self):
        self.usuarios = []

    def registrar(self, usuario):
        self.usuarios.append(usuario)

    def mostrar(self):
        return self.usuarios

    def buscar(self, nombre):
        for usuario in self.usuarios:
            if usuario["nombre"] == nombre:
                return usuario
        return None

    def actualizar(self, nombre, datos):
        usuario = self.buscar(nombre)
        if usuario is not None:
            usuario.update(datos)
            return True
        return False

    def eliminar(self, nombre):
        usuario = self.buscar(nombre)
        if usuario is not None:
            self.usuarios.remove(usuario)
            return True
        return False