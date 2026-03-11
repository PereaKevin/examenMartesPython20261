import sys

# Almacenamiento global (lista de diccionarios como indica tu diagrama)
usuarios_sistema = []
base_datos_login = {} # Para validar credenciales rápido

def menu_principal():
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Registro de Usuario")
        print("2. Login de Usuario")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registro_usuario()
        elif opcion == "2":
            if login_usuario():
                menu_opciones()
        elif opcion == "3":
            print("Saliendo del sistema...")
            sys.exit()
        else:
            print("Opción no válida.")

def registro_usuario():
    print("\n--- REGISTRO ---")
    correo = input("Ingrese correo: ")
    contrasena = input("Ingrese contraseña: ")
    
    # Guardar en nuestro "diccionario_usuarios" para el login
    base_datos_login[correo] = contrasena
    print("Usuario guardado exitosamente.")

def login_usuario():
    print("\n--- LOGIN ---")
    intentos = 0
    max_intentos = 3

    while intentos < max_intentos:
        correo = input("Correo: ")
        pw = input("Contraseña: ")

        if correo in base_datos_login and base_datos_login[correo] == pw:
            print("Login exitoso.")
            return True
        else:
            intentos += 1
            restantes = max_intentos - intentos
            print(f"Credenciales incorrectas. Intentos restantes: {restantes}")
    
    print("CUENTA BLOQUEADA TEMPORALMENTE.")
    return False

def menu_opciones():
    while True:
        print("\n--- MENÚ DE OPCIONES ---")
        print("1. Gestionar Usuarios")
        print("2. Salir")
        opcion = input("Seleccione: ")

        if opcion == "1":
            gestionar_usuarios()
        elif opcion == "2":
            break

def gestionar_usuarios():
    # Siguiendo los campos de tu diagrama: Id, nombre, documento, estrato, consumo, estado
    print("\n--- AGREGAR USUARIO A GESTIÓN ---")
    try:
        user_data = {
            "id": int(input("ID (int): ")),
            "nombre": input("Nombre (str): "),
            "documento": input("Documento (str/int): "),
            "estrato": int(input("Estrato (1 a 6): ")),
            "consumo": float(input("Consumo energético (kWh): ")),
            "estado": input("Estado (ACTIVO/SUSPENDIDO): ").upper()
        }
        usuarios_sistema.append(user_data)
        
        # Opción de ordenar como indica el diagrama (por nombre de A a Z)
        print("\nOrdenando usuarios por nombre...")
        usuarios_sistema.sort(key=lambda x: x['nombre'])
        
        print("Lista de usuarios actual:")
        for u in usuarios_sistema:
            print(u)
            
    except ValueError:
        print("Error: Ingrese el tipo de dato correcto.")

if __name__ == "__main__":
    menu_principal()