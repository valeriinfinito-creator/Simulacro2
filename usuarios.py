# usuarios.py

usuarios = {
    "admin": {
        "password": "1234",
        "rol": "administrador"
    }
}

def login():
    print("INICIO DE SESIÓN")
    intentos = 0

    while intentos < 3:
        usuario = input("Usuario: ").strip()
        password = input("Contraseña: ").strip()

        if usuario in usuarios and usuarios[usuario]["password"] == password:
            print("Inicio de sesión exitoso")
            return True
        
        intentos += 1
        print(f"Credenciales incorrectas ({intentos}/3)\n")

    print("Máximo de intentos alcanzado. Saliendo")
    return False
