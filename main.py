from negocio.gestor_usuarios import GestorUsuarios
from negocio.notificador import Notificador, ObservadorConsola
from datos.fabricaAlmacenamiento import FabricaLista
from datos.almacenamientoConRegistro import AlmacenamientoConRegistro
from presentacion.menu import mostrar_menu
from presentacion.interfaz import(
    registrar_usuario,
    mostrar_usuarios,
    buscar_usuario,
    actualizar_usuario,
    eliminar_usuario
)

# L: se puede sustituir una implementación por otra

notificador = Notificador()
notificador.agregar_observador(ObservadorConsola())

fabrica = FabricaLista()
almacenamiento = fabrica.crear_almacenamiento()
almacenamiento = AlmacenamientoConRegistro(almacenamiento)

gestor = GestorUsuarios(almacenamiento, notificador)

opcion = ""

while opcion != "6":
    mostrar_menu()
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        registrar_usuario(gestor)
    elif opcion == "2":
        mostrar_usuarios(gestor)
    elif opcion == "3":
        buscar_usuario(gestor)
    elif opcion == "4":
        actualizar_usuario(gestor)
    elif opcion == "5":
        eliminar_usuario(gestor)
    elif opcion == "6":
        print("Saliendo del sistema")
    else:
        print("Opción incorrecta")
