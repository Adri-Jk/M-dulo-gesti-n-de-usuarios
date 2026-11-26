from .almacenamientoUsuarios import AlmacenamientoUsuarios
import json
import os

# O: se agrega una nueva forma de guardar sin modificar el gestor
class AlmacenamientoArchivo(AlmacenamientoUsuarios):
    def __init__(self, archivo="usuarios.json"):
        self.archivo = archivo

    def cargar_usuarios(self):
        if not os.path.exists(self.archivo):
            return []
        with open(self.archivo, "r", encoding="utf-8") as f:
            return json.load(f)

    def guardar_usuarios(self, usuarios):
        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump(usuarios, f, indent=4, ensure_ascii=False)

    def registrar(self, usuario):
        usuarios = self.cargar_usuarios()
        usuarios.append(usuario)
        self.guardar_usuarios(usuarios)

    def mostrar(self):
        return self.cargar_usuarios()

    def buscar(self, nombre):
        for usuario in self.cargar_usuarios():
            if usuario["nombre"] == nombre:
                return usuario
        return None

    def actualizar(self, nombre, datos):
        usuarios = self.cargar_usuarios()
        for usuario in usuarios:
            if usuario["nombre"] == nombre:
                usuario.update(datos)
                self.guardar_usuarios(usuarios)
                return True
        return False

    def eliminar(self, nombre):
        usuarios = self.cargar_usuarios()
        nuevos = [
            usuario for usuario in usuarios
            if usuario["nombre"] != nombre
        ]
        if len(nuevos) == len(usuarios):
            return False
        self.guardar_usuarios(nuevos)
        return True