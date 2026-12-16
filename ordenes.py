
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
    print("ID de la orden:", nueva_orden["id_orden"])
    print("Placa:", placa)
    print("Motivo:", motivo)
    print("Fecha de ingreso:", nueva_orden["fecha_ingreso"])
    print("Estado:", nueva_orden["estado"])


def asignar_mecanico():
    ordenes = cargar_datos(ARCHIVO_ORDENES)

    print("\n--- ASIGNAR MECÁNICO ---")

    id_orden = input("Ingrese el ID de la orden de servicio: ").strip()

    orden_encontrada = None

    for orden in ordenes:
        if orden["id_orden"] == id_orden:
            orden_encontrada = orden
            break

    if orden_encontrada is None:
        print("Error: no existe una orden con ese ID.")
        return

    mecanico = input("Ingrese el nombre del mecánico: ").strip()

    if not mecanico:
        print("Error: debe ingresar el nombre del mecánico.")
        return

    orden_encontrada["mecanico"] = mecanico

    guardar_ordenes(ordenes)

    print("\nMecánico asignado correctamente.")
    print("Orden:", id_orden)
    print("Mecánico:", mecanico)


def actualizar_estado():
    ordenes = cargar_datos(ARCHIVO_ORDENES)

    print("\n--- ACTUALIZAR ESTADO DE REPARACIÓN ---")

    id_orden = input("Ingrese el ID de la orden de servicio: ").strip()

    orden_encontrada = None

    for orden in ordenes:
        if orden["id_orden"] == id_orden:
            orden_encontrada = orden
            break

    if orden_encontrada is None:
        print("Error: no existe una orden con ese ID.")
        return

    print("\nEstados disponibles:")
    print("1. Recibida")
    print("2. En reparación")
    print("3. Pendiente de repuestos")
    print("4. Reparada")
    print("5. Entregada")

    opcion = input("Seleccione el nuevo estado: ").strip()

    estados = {
        "1": "Recibida",
        "2": "En reparación",
        "3": "Pendiente de repuestos",
        "4": "Reparada",
        "5": "Entregada"
    }

    if opcion not in estados:
        print("Error: opción no válida.")
        return

    orden_encontrada["estado"] = estados[opcion]

    guardar_ordenes(ordenes)

    print("\nEstado actualizado correctamente.")
    print("Orden:", id_orden)
    print("Nuevo estado:", orden_encontrada["estado"])


if __name__ == "__main__":
    print("\n--- SISTEMA MOTORÁPIDO ---")
    print("1. Crear orden de servicio")
    print("2. Asignar mecánico")
    print("3. Actualizar estado de reparación")

    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        crear_orden_servicio()
    elif opcion == "2":
        asignar_mecanico()
    elif opcion == "3":
        actualizar_estado()
    else:
        print("Opción no válida.")
