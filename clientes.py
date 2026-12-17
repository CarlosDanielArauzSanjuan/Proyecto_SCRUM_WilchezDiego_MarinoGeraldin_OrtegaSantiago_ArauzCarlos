
import json
import os

ARCHIVO_CLIENTES = "datos/clientes.json"


def cargar_clientes():
    if not os.path.exists(ARCHIVO_CLIENTES):
        os.makedirs("datos", exist_ok=True)

        with open(ARCHIVO_CLIENTES, "w", encoding="utf-8") as archivo:
            json.dump([], archivo)

    with open(ARCHIVO_CLIENTES, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_clientes(clientes):
    with open(ARCHIVO_CLIENTES, "w", encoding="utf-8") as archivo:
        json.dump(clientes, archivo, indent=4, ensure_ascii=False)


def registrar_cliente():
    clientes = cargar_clientes()

    print("\n--- REGISTRO DE CLIENTES ---")

    nombre = input("Nombre completo: ").strip()
    cedula = input("Número de cédula: ").strip()
    celular = input("Número de celular: ").strip()

    if not nombre or not cedula or not celular:
        print("Error: todos los campos son obligatorios.")
        return

    if not cedula.isdigit():
        print("Error: la cédula debe contener solamente números.")
        return

    if not celular.isdigit() or len(celular) != 10:
        print("Error: ingrese un celular válido de 10 dígitos.")
        return

    for cliente in clientes:
        if cliente["cedula"] == cedula:
            print("Error: ya existe un cliente con esa cédula.")
            return

    nuevo_cliente = {
        "nombre": nombre,
        "cedula": cedula,
        "celular": celular
    }

    clientes.append(nuevo_cliente)
    guardar_clientes(clientes)

    print("Cliente registrado correctamente.")


if __name__ == "__main__":
    registrar_cliente()
