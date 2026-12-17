from motos import cargar_datos, ARCHIVO_CLIENTES, ARCHIVO_MOTOS

def mostrar_celular_si_lista(orden):
    motos = cargar_datos(ARCHIVO_MOTOS)
    clientes = cargar_datos(ARCHIVO_CLIENTES)

    moto = None
    for m in motos:
        if m ["placa"] == orden["placa"]:
            moto = m
            break

    cliente = None
    if moto is not None:
        for c in clientes:
            if c["cedula"] == moto["cedula propietario"]:
                cliente = c
                break

    print("\n*** LA MOTO ESTÁ LISTA: AVISAR AL CLIENTE ***")
    print("Placa:", orden["placa"])

    if cliente is not None and cliente.get("celular"):
        print("Cliente:", cliente["nombre"])
        print("Celular:", cliente["celular"])
    else:
        print("Falta el dato: no hay  un celular registrado para este cliente.")