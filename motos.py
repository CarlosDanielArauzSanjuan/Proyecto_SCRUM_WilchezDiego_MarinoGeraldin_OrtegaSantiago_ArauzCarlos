
import json
import os
import re

CARPETA_DATOS = os.path.join(os.path.dirname(__file__), "datos")
ARCHIVO_CLIENTES = os.path.join(CARPETA_DATOS, "clientes.json")
ARCHIVO_MOTOS = os.path.join(CARPETA_DATOS, "motos.json")


def cargar_datos(archivo):
    os.makedirs(CARPETA_DATOS, exist_ok=True)

    if not os.path.exists(archivo):
        with open(archivo, "w", encoding="utf-8") as archivo_json:
            json.dump([], archivo_json)

    with open(archivo, "r", encoding="utf-8") as archivo_json:
        return json.load(archivo_json)


def guardar_motos(motos):
    with open(ARCHIVO_MOTOS, "w", encoding="utf-8") as archivo:
        json.dump(motos, archivo, indent=4, ensure_ascii=False)


def validar_placa(placa):
    patron = r"^[A-Z]{3}[0-9]{2}[A-Z]$"
    return re.fullmatch(patron, placa) is not None


def registrar_motocicleta():
    clientes = cargar_datos(ARCHIVO_CLIENTES)
    motos = cargar_datos(ARCHIVO_MOTOS)

    print("\n--- REGISTRO DE MOTOCICLETAS ---")

    cedula = input("Cédula del propietario: ").strip()

    cliente_encontrado = None

    for cliente in clientes:
        if cliente["cedula"] == cedula:
            cliente_encontrado = cliente
            break

    if cliente_encontrado is None:
        print("Error: no existe un cliente con esa cédula.")
        return

    placa = input("Placa de la motocicleta: ").strip().upper()

    if not validar_placa(placa):
        print("Error: la placa debe tener el formato ABC12D.")
        return
    for moto in motos:
        if moto["placa"] == placa:
            print("Error: ya existe una motocicleta registrada con esa placa.")
            return

    marca = input("Marca: ").strip()
    modelo = input("Modelo: ").strip()
    kilometraje = input("Kilometraje: ").strip()

    if not marca or not modelo or not kilometraje:
        print("Error: todos los campos son obligatorios.")
        return

    if not kilometraje.isdigit():
        print("Error: el kilometraje debe ser un número entero.")
        return

    nueva_moto = {
        "placa": placa,
        "marca": marca,
        "modelo": modelo,
        "kilometraje": int(kilometraje),
        "cedula_propietario": cedula
    }

    motos.append(nueva_moto)
    guardar_motos(motos)

    print("\nMotocicleta registrada correctamente.")
    print("Propietario:", cliente_encontrado["nombre"])
    print("Placa:", placa)
    print("Marca:", marca)
    print("Modelo:", modelo)
    print("Kilometraje:", kilometraje)


if __name__ == "__main__":
    registrar_motocicleta()
