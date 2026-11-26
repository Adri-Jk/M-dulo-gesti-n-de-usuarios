# Funciones para interactuar con el usuario
def registrar_usuario(gestor):
    nombre = input("Ingrese el nombre: ")
    correo = input("Ingrese el correo: ")
    edad = input("Ingrese la edad: ")

    usuario = {
        "nombre": nombre,
        "correo": correo,
        "edad": edad
    }
    if gestor.registrar(usuario):
        print("Usuario registrado")
    else:
        print("Ya existe un usuario con ese nombre")

def mostrar_usuarios(gestor):
    usuarios = gestor.mostrar()
    if len(usuarios) == 0:
        print("No hay usuarios registrados")
    else:
        for usuario in usuarios:
            print("Nombre:", usuario["nombre"])
            print("Correo:", usuario["correo"])
            print("Edad:", usuario["edad"])
            print("--------------------")

def buscar_usuario(gestor):
    nombre = input("Ingrese nombre: ")
    usuario = gestor.buscar(nombre)
    if usuario is None:
        print("Usuario no encontrado")
    else:
        print("Nombre:", usuario["nombre"])
        print("Correo:", usuario["correo"])
        print("Edad:", usuario["edad"])
        print("--------------------")

def actualizar_usuario(gestor):
    nombre = input("Ingrese nombre del usuario a actualizar: ")
    if gestor.buscar(nombre) is None:
        print("Usuario no encontrado")
        return
    nuevo_nombre = input("Ingrese el nuevo nombre: ")
    nuevo_correo = input("Ingrese el nuevo correo: ")
    nueva_edad = input("Ingrese la nueva edad: ")

    datos = {
        "nombre": nuevo_nombre,
        "correo": nuevo_correo,
        "edad": nueva_edad
    }
    if gestor.actualizar(nombre, datos):
        print("Usuario actualizado")
    else:
        print("Usuario no encontrado")

def eliminar_usuario(gestor):
    nombre = input("Ingrese el nombre del usuario a eliminar: ")
    if gestor.eliminar(nombre):
        print("Usuario eliminado")
    else:
        print("Usuario no encontrado")
