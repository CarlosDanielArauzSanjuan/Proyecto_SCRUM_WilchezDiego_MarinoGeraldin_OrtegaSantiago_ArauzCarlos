from datetime import datetime

from cobros import calcular_total, dinero
from ordenes import cargar_datos, ARCHIVO_ORDENES

DIAS_ATRASO = 3

def informe_diario():
    ordenes = cargar_datos(ARCHIVO_ORDENES)

    print("\n--- INFORME DIARIO ---")

    fecha = input("Fecha (AAAA-MM-DD) ").strip()

    if not fecha:
        fecha = datetime.now().strftime("%Y-%m-%d")
    try:
        datetime.strptime(fecha, "%Y-%m-%d")
    except ValueError:
        print("Error : la fehca debe tener el formato AAAA-MM-DD")
        return

    recibidas = [o for o in ordenes if o["fecha_ingreso"] == fecha]
    entregadas = [o for o in ordenes if o.get("fecha_entrega") == fecha]
    facturado = sum(calcular_total(o) for o in entregadas)

    print(f"\nInforme del {fecha}")
    print("  Motos recibidas:", len(recibidas))
    print("  Motos entregadas:", len(entregadas))
    print("  Total facturado:", dinero(facturado))

def motos_atrasadas():
    ordenes = cargar_datos(ARCHIVO_ORDENES)

    print(f"\n--- MOTOS CON MÁS DE {DIAS_ATRASO} DÍAS EN EL TALLER ---")

    hoy = datetime.now().date()
    atrasadas = []

    for orden in ordenes:
        if orden["estado"] in ("reparada","entregada"):
            continue

        ingreso = datetime.strptime(orden["fecha_ingreso"],"%Y-%m-%d").date()
        dias = (hoy - ingreso).days

        if dias > DIAS_ATRASO:
            atrasadas.append((orden, dias))

    if not atrasadas:
        print("no hay motos atrasadas")
        return

    for orden, dias in atrasadas:
        print(f"  Placa {orden['placa']} | Estado: {orden['estado']} | "
            f"{dias} días")


if __name__ == "__main__":
    informe_diario()
    motos_atrasadas()