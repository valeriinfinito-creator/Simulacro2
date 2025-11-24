# libros.py

libros = [
    {"id": 1, "titulo": "Harry Potter", "disponible": True},
    {"id": 2, "titulo": "El Principito", "disponible": True},
    {"id": 3, "titulo": "1984", "disponible": False}
]

def mostrar_libros():
    print("LISTA DE LIBROS")
    for libro in libros:
        estado = "Disponible" if libro["disponible"] else "Prestado"
        print(f'{libro["id"]}. {libro["titulo"]} — {estado}')
