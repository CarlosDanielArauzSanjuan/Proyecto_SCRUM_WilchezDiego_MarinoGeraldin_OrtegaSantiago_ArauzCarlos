
from motos import cargar_datos, ARCHIVO_MOTOS
from ordenes import ARCHIVO_ORDENES


def consultar_historial():
    motos = cargar_datos(ARCHIVO_MOTOS)
    ordenes = cargar_datos(ARCHIVO_ORDENES)

    print("\n--- HISTORIAL DE SERVICIOS ---")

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

    # Solo las órdenes de esta placa: no se mezclan con otras motos.
    historial = [orden for orden in ordenes if orden["placa"] == placa]

    if not historial:
        print("Esta motocicleta no tiene servicios registrados.")
        return

    print(f"\nServicios de la moto {placa}:")
    for orden in historial:
        print("\n  Orden:", orden["id_orden"])
        print("  Fecha de ingreso:", orden["fecha_ingreso"])
        print("  Motivo:", orden["motivo"])
        print("  Estado:", orden["estado"])
        print("  Mecánico:", orden.get("mecanico", "sin asignar"))
        for repuesto in orden.get("repuestos", []):
            print(f"  Repuesto: {repuesto['nombre']} x{repuesto['cantidad']}")


if __name__ == "__main__":
    consultar_historial()