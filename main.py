# main.py

from usuarios import login
from libros import mostrar_libros
from prestamo import registrar_prestamo, devolver_libro

def menu():
    while True:
        print(" MENÚ PRINCIPAL")
        print("1. Ver libros")
        print("2. Registrar préstamo")
        print("3. Devolver libro")
        print("4. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            mostrar_libros()
        elif opcion == "2":
            registrar_prestamo()
        elif opcion == "3":
            devolver_libro()
        elif opcion == "4":
            print("Saliendo del sistema")
            break
        else:
            print("Opción inválida. Intente nuevamente")


# PROGRAMA PRINCIPAL
if login():
    menu()
else:
    print("Programa finalizado por fallos de inicio de sesión")
