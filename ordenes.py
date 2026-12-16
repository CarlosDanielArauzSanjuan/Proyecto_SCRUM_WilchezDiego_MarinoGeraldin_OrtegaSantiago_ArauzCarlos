
import json
import os
from datetime import datetime

CARPETA_DATOS = os.path.join(os.path.dirname(__file__), "datos")
ARCHIVO_MOTOS = os.path.join(CARPETA_DATOS, "motos.json")
ARCHIVO_ORDENES = os.path.join(CARPETA_DATOS, "ordenes.json")


def cargar_datos(archivo):
    os.makedirs(CARPETA_DATOS, exist_ok=True)

    if not os.path.exists(archivo):
        with open(archivo, "w", encoding="utf-8") as archivo_json:
            json.dump([], archivo_json)

    with open(archivo, "r", encoding="utf-8") as archivo_json:
        return json.load(archivo_json)


def guardar_ordenes(ordenes):
    with open(ARCHIVO_ORDENES, "w", encoding="utf-8") as archivo:
        json.dump(ordenes, archivo, indent=4, ensure_ascii=False)


def crear_orden_servicio():
    motos = cargar_datos(ARCHIVO_MOTOS)
    ordenes = cargar_datos(ARCHIVO_ORDENES)

    print("\n--- CREAR ORDEN DE SERVICIO ---")

    placa = input("Ingrese la placa de la motocicleta: ").strip().upper()

    moto_encontrada = None

    for moto in motos:
        if moto["placa"] == placa:
            moto_encontrada = moto
            break

    if moto_encontrada is None:
        print("Error: no existe una motocicleta registrada con esa placa.")
        return

    motivo = input("Motivo del ingreso al taller: ").strip()

    if not motivo:
        print("Error: debe ingresar el motivo del servicio.")
        return

    nueva_orden = {
        "id_orden": datetime.now().strftime("%Y%m%d%H%M%S%f"),
        "placa": placa,
        "motivo": motivo,
        "fecha_ingreso": datetime.now().strftime("%Y-%m-%d"),
        "estado": "Recibida"
    }

    ordenes.append(nueva_orden)
    guardar_ordenes(ordenes)

    print("\nOrden de servicio creada correctamente.")
    print("Placa:", placa)
    print("Motivo:", motivo)
    print("Fecha de ingreso:", nueva_orden["fecha_ingreso"])
    print("Estado:", nueva_orden["estado"])


if __name__ == "__main__":
    crear_orden_servicio()
