from clientes import registrar_cliente
from motos import registrar_motocicleta
from consultas import consultar_motocicleta_por_placa
from ordenes import crear_orden_servicio, asignar_mecanico, actualizar_estado
from historial import consultar_historial
from cobros import (registrar_repuesto, registrar_mano_obra,mostrar_total, consultar_cobros)
from informes import informe_diario, motos_atrasadas

OPCIONES = {
    "1": ("Registrar cliente", registrar_cliente),
    "2": ("Registrar motocicleta", registrar_motocicleta),
    "3": ("Consultar motocicleta por placa", consultar_motocicleta_por_placa),
    "4": ("Crear orden de servicio", crear_orden_servicio),
    "5": ("Asignar mecánico", asignar_mecanico),
    "6": ("Actualizar estado de reparación", actualizar_estado),
    "7": ("Consultar historial por placa ", consultar_historial),
    "8": ("Registrar repuesto ", registrar_repuesto),
    "9": ("Registrar mano de obra ", registrar_mano_obra),
    "10": ("Ver total de una orden ", mostrar_total),
    "11": ("Consultar cobros ", consultar_cobros),
    "12": ("Informe diario ", informe_diario),
    "13": ("Motos atrasadas ", motos_atrasadas),
}


def main():
    while True:
        print("\n--- SISTEMA MOTORÁPIDO ---")
        for clave, (texto, _) in OPCIONES.items():
            print(f"{clave}. {texto}")
        print("0. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "0":
            print("Hasta luego.")
            break
        if opcion in OPCIONES:
            OPCIONES[opcion][1]()
        else:
            print("Opción no válida. Escriba un número del 0 al 13.")


if __name__ == "__main__":
    main()