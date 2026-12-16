
import json
import os

CARPETA_DATOS = os.path.join(os.path.dirname(__file__), "datos")
ARCHIVO_MOTOS = os.path.join(CARPETA_DATOS, "motos.json")


def consultar_motocicleta_por_placa():
    if not os.path.exists(ARCHIVO_MOTOS):
        print("Error: no existe el archivo de motocicletas.")
        return

    with open(ARCHIVO_MOTOS, "r", encoding="utf-8") as archivo:
        motos = json.load(archivo)

    print("\n--- CONSULTAR MOTOCICLETA POR PLACA ---")

    placa = input("Ingrese la placa de la motocicleta: ").strip().upper()

    if not placa:
        print("Error: debe ingresar una placa.")
        return

    moto_encontrada = None

    for moto in motos:
        if moto["placa"] == placa:
            moto_encontrada = moto
            break

    if moto_encontrada is None:
        print("No se encontró una motocicleta con esa placa.")
        return

    print("\n--- DATOS DE LA MOTOCICLETA ---")
    print("Placa:", moto_encontrada["placa"])
    print("Marca:", moto_encontrada["marca"])
    print("Modelo:", moto_encontrada["modelo"])
    print("Kilometraje:", moto_encontrada["kilometraje"])
    print("Cédula del propietario:", moto_encontrada["cedula_propietario"])


if __name__ == "__main__":
    consultar_motocicleta_por_placa()
