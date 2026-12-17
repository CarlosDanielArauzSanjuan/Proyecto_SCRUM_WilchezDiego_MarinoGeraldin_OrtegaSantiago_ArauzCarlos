from ordenes import cargar_datos, guardar_ordenes, ARCHIVO_ORDENES

def dinero(valor):
    return f"${valor:,.0f}".replace(",", ".")

def pedir_numero(mensaje,entero=False):
    texto = input(mensaje).strip().replace()(",",".")
    try:
        return int(texto) if entero else float(texto)
    except ValueError:
        print("Error:escriba solo numeros.")
        return None 

def pedir_orden(ordenes):
    if not ordenes:
        print("No hay ordenes registradas")
        return None

    print("\n ordenes registradas:")
    for orden in ordenes:
        print(f"  ID {orden['id_orden']} | Placa {orden['placa']} | "
            f"Estado: {orden['estado']}")

    id_orden = input("ingrese el ID de la roden de servicio: ").strip()

    for orden in ordenes:
        if orden["id_orden"] == id_orden:
            return orden 

    print("Error: no existe una orden con ese ID ")
    return None 

def total_repuestos(orden):
    return sum (r["cantidad"] * r["precio_unitario"]
            for r in orden.get("repuestos", []))

def calcular_total(orden):
    return orden.get("mano_obra", 0) + total_repuestos(orden)

def registrar_repuesto():
    ordenes = cargar_datos(ARCHIVO_ORDENES)
    print("\n--- REGISTRAR REPUESTO ---")

    orden = pedir_orden(ordenes)
    if orden is None:
        return

    nombre = input("Nombre del repuesto:").strip()
    if not nombre:
        print("Error: debe ingresar el nombre del repuesto ")
        return

    cantidad = pedir_numero("Cantidad:",entero=True)
    if cantidad is None:
        return
    if cantidad <= 0:
        print("Error: el precio no puede ser negativo")
        return

    orden.setdefault("repuestos", []).append({
        "nombre": nombre,
        "cantidad": cantidad,
        "precio_unitario": precio
    })
    guardar_ordenes(ordenes)

    print("\nRepuesto registrado correctamente.")
    print("Orden:", orden["id_orden"])
    print("Costo del repuesto:", dinero(cantidad * precio))

def registrar_mano_obra():
    ordenes = cargar_datos(ARCHIVO_ORDENES)

    print("\n--- REGISTRAR MANO DE OBRA ---")

    orden = pedir_orden(ordenes)
    if orden is None:
        return

    valor = pedir_numero("valor de la mano de obra: ")
    if valor is None:
        return
    if valor < 0:
        print("Error: la mano de obra no puede ser negativa")
        return

    orden["mano_obra"] = valor
    guardar_ordenes(ordenes)

    print("\nMano de obra registrada correctamente.")
    print("Orden:", orden["id_orden"])
    print("Valor:", dinero(valor))


def imprimir_cobro(orden):
    print(f"\nOrden {orden['id_orden']} | Placa {orden['placa']}")

    if "mano_obra" in orden:
        print("mano de obra:",dinero(orden["mano_obra"]))
    else:
        print("mano de obra sin registrar")

    for r in orden.get("repuestos", []):
        costo = r["cantidad"] * r["precio_unitario"]
        print(f"  {r['nombre']}: {r['cantidad']} x "
            f"{dinero(r['precio_unitario'])} = {dinero(costo)}")

    print("  TOTAL:", dinero(calcular_total(orden)))

def mostrar_total():
    ordenes = cargar_datos(ARCHIVO_ORDENES)

    print("\n--- TOTAL DEL SERVICIO ---")

    orden = pedir_orden(ordenes)
    if orden is None:
        return

    imprimir_cobro(orden)

def consultar_cobros():
    ordenes = cargar_datos(ARCHIVO_ORDENES)

    print("\n--- COBROS DE LAS ÓRDENES ---")

    con_cobro = [orden for orden in ordenes if tiene_cobro(orden)]

    if not con_cobro:
        print("No hay cobros registrados.")
        return

    for orden in con_cobro:
        imprimir_cobro(orden)


if __name__ == "__main__":
    consultar_cobros()




