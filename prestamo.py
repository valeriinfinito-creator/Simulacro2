# prestamos.py

from libros import libros

prestamos = []

def registrar_prestamo():
    print("REGISTRAR PRÉSTAMO")

    nombre = input("Nombre del lector: ").strip()
    id_libro = int(input("ID del libro a prestar: "))

    # Buscar libro
    for libro in libros:
        if libro["id"] == id_libro:
            if libro["disponible"]:
                libro["disponible"] = False
                prestamos.append({
                    "lector": nombre,
                    "id_libro": id_libro,
                    "estado": "prestado"
                })
                print("Préstamo registrado correctamente")
            else:
                print("El libro ya está prestado")
            return

    print(" El libro no existe")


def devolver_libro():
    print("DEVOLVER LIBRO")
    id_libro = int(input("ID del libro a devolver: "))

    # Buscar libro
    for libro in libros:
        if libro["id"] == id_libro:
            if not libro["disponible"]:
                libro["disponible"] = True

                # Cambiar estado en el registro
                for p in prestamos:
                    if p["id_libro"] == id_libro and p["estado"] == "prestado":
                        p["estado"] = "devuelto"

                print("Libro devuelto exitosamente")
            else:
                print("Este libro no estaba prestado")
            return

    print("Libro no encontrado")
