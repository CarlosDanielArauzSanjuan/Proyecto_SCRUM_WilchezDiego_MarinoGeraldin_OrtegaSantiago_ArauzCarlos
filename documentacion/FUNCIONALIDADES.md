# Requisitos funcionales — MotoRápido

Este documento recoge las historias de usuario, funcionalidades, criterios de aceptación y restricciones de las tarjetas RF01–RF16 del Kanban. Se mantiene el contenido alineado con las tarjetas del proyecto.

## Épica 1 — Registro de clientes, motocicletas y órdenes

### RF01 — Registrar clientes
**Historia:** Como Laura, quiero registrar nombre, cédula y celular de los clientes, para relacionarlos con sus motocicletas.

**Funcionalidad:** Guardar los datos del cliente.

**Criterios de aceptación:**
- Solicita nombre, cédula y celular.
- No guarda campos obligatorios incompletos.
- No permite cédulas duplicadas.
- Confirma el registro o informa claramente el error.
- Conserva los datos al reiniciar (JSON).

**Restricciones:** Python, consola, JSON y funcionamiento sin internet.

### RF02 — Registrar motocicletas
**Historia:** Como Laura, quiero registrar placa, marca, modelo y kilometraje de cada motocicleta y asociarla a un cliente, para identificar las motos que ingresan al taller.

**Funcionalidad:** Guardar los datos de la motocicleta vinculados a un cliente existente.

**Criterios de aceptación:**
- Solicita placa, marca, modelo y kilometraje de llegada.
- Permite seleccionar un cliente previamente registrado.
- Rechaza datos obligatorios incompletos.
- El kilometraje debe ser numérico y mayor o igual a cero.
- Confirma el registro y conserva los datos al reiniciar.

**Restricciones:** Python, consola, JSON y funcionamiento sin internet.

### RF03 — Validar formato de placas
**Historia:** Como Laura, quiero que el sistema valide el formato de las placas, para evitar registros incorrectos de motocicletas.

**Funcionalidad:** Comprobar el formato de placa indicado: tres letras, dos números y una letra final (ABC12D).

**Criterios de aceptación:**
- Acepta tres letras, dos números y una letra final.
- Rechaza caracteres, longitudes u orden incorrectos.
- Informa claramente si el formato es inválido.
- Valida antes de guardar la moto.

**Restricciones:** Usar el formato especificado en el enunciado.

### RF04 — Evitar placas duplicadas
**Historia:** Como Laura, quiero impedir el registro de una placa ya guardada, para evitar motocicletas duplicadas.

**Funcionalidad:** Comparar la nueva placa con las placas de motocicletas existentes antes de guardarla.

**Criterios de aceptación:**
- Rechaza una placa que ya esté registrada.
- Informa claramente que la placa existe.
- Permite registrar una placa válida que no esté duplicada.

**Restricciones:** Verificar contra los datos guardados en JSON.

### RF05 — Crear órdenes de servicio
**Historia:** Como Laura, quiero registrar cada motocicleta que ingresa al taller y el motivo de atención, para iniciar su servicio.

**Funcionalidad:** Crear una orden vinculada con una moto registrada e indicar el motivo y la fecha de ingreso.

**Criterios de aceptación:**
- Guarda la orden asociada a una motocicleta existente.
- Conserva motivo y fecha.
- Confirma el registro.
- Rechaza datos obligatorios incompletos.

**Restricciones:** Los datos se almacenan en archivos JSON y la aplicación funciona desde consola, sin internet.

### RF06 — Asignar mecánico
**Historia:** Como Laura, quiero asignar cada motocicleta a uno de los tres mecánicos, para distribuir el trabajo del taller.

**Funcionalidad:** Asociar una orden de servicio con el mecánico elegido.

**Criterios de aceptación:**
- Permite seleccionar uno de los tres mecánicos.
- Guarda y muestra la asignación.
- No asigna órdenes inexistentes.

**Restricciones:** Los datos se almacenan en JSON; uso desde consola y sin internet.

## Épica 2 — Seguimiento y consulta de reparaciones

### RF07 — Actualizar estado de reparación
**Historia:** Como mecánico, quiero actualizar el estado de una motocicleta asignada, para reflejar el avance de la reparación.

**Funcionalidad:** Cambiar entre Recibida, En diagnóstico, En reparación, Lista y Entregada.

**Criterios de aceptación:**
- Permite los estados definidos.
- Guarda el cambio.
- Informa éxito o error.
- Impide estados no válidos.

**Restricciones:** El mecánico actualiza solo las motos asignadas; persistencia JSON.

### RF08 — Consultar motocicleta por placa
**Historia:** Como trabajador, quiero buscar una moto por su placa, para conocer el estado de reparación.

**Funcionalidad:** Consultar por placa y mostrar la moto y su estado actual.

**Criterios de aceptación:**
- Muestra datos de una placa existente.
- Informa cuando no hay coincidencia.
- No modifica información.

**Restricciones:** Búsqueda local en archivos JSON desde consola.

### RF09 — Consultar historial de servicios
**Historia:** Como trabajador, quiero consultar el historial de servicios de una motocicleta, para conocer sus atenciones anteriores.

**Funcionalidad:** Mostrar las órdenes y trabajos vinculados a la placa.

**Criterios de aceptación:**
- Lista los servicios asociados.
- Muestra fechas y motivos disponibles.
- Informa si aún no hay historial.

**Restricciones:** Consulta local de datos JSON.

## Épica 3 — Repuestos, mano de obra y costos

### RF10 — Registrar repuestos utilizados
**Historia:** Como mecánico, quiero registrar los repuestos usados en una reparación, para incluirlos en el costo del servicio.

**Funcionalidad:** Asociar repuesto, cantidad y costo a una orden.

**Criterios de aceptación:**
- Guarda repuesto y cantidad.
- Valida valores obligatorios y costo.
- Permite consultar lo registrado.

**Restricciones:** Persistencia JSON; sin base de datos.

### RF11 — Registrar mano de obra
**Historia:** Como mecánico, quiero registrar trabajos y costos de mano de obra, para documentar el servicio realizado.

**Funcionalidad:** Agregar descripción del trabajo y costo a la orden.

**Criterios de aceptación:**
- Guarda descripción y valor.
- Rechaza datos incompletos o costos inválidos.
- Deja disponible el registro para el cálculo.

**Restricciones:** Datos almacenados en JSON.

### RF12 — Calcular valor total del servicio
**Historia:** Como Don Hernán, quiero calcular el total de una orden, para conocer cuánto debe pagar el cliente.

**Funcionalidad:** Sumar costos de repuestos y mano de obra.

**Criterios de aceptación:**
- Suma los conceptos asociados a la orden.
- Muestra el total.
- Totaliza cero si no hay conceptos.

**Restricciones:** Cálculo local con valores almacenados en JSON.

## Épica 4 — Informes y control del taller

### RF13 — Generar reportes diarios
**Historia:** Como Don Hernán, quiero consultar un reporte diario de motos recibidas, entregadas y facturadas, para revisar la actividad del taller.

**Funcionalidad:** Filtrar órdenes por fecha y presentar esos conteos/listados.

**Criterios de aceptación:**
- Incluye registros del día seleccionado.
- Separa recibidas, entregadas y facturadas.
- Muestra cuando no hay resultados.

**Restricciones:** Acceso de Don Hernán; consulta local de JSON.

### RF14 — Identificar motocicletas atrasadas
**Historia:** Como Don Hernán, quiero identificar motos con más de tres días en el taller que aún no están listas, para darles seguimiento.

**Funcionalidad:** Filtrar órdenes con antigüedad mayor a tres días y estado distinto de Lista/Entregada.

**Criterios de aceptación:**
- Incluye motos que cumplen ambas condiciones.
- Excluye las que no.
- Muestra placa, días y estado.

**Restricciones:** Cálculo local con fechas guardadas en JSON.

### RF15 — Manejar usuarios y permisos
**Historia:** Como administrador del taller, quiero controlar el acceso según el cargo, para limitar cada función a quien corresponde.

**Funcionalidad:** Aplicar permisos: Laura registra clientes, motos y órdenes; mecánicos actualizan estados de motos asignadas; Don Hernán controla dinero y reportes.

**Criterios de aceptación:**
- Permite acciones autorizadas por rol.
- Bloquea acciones no autorizadas con mensaje claro.
- Valida usuario/rol antes de ejecutar.

**Restricciones:** Simulación local de usuarios y roles; sin frameworks ni servicios externos.

## Épica 5 — Solicitud para Sprint 2

### RF16 — Mostrar celular del cliente al quedar lista (Sprint 2)
**Historia:** Como trabajador, quiero consultar el celular del cliente cuando la moto esté lista, para contactarlo para la entrega.

**Funcionalidad:** Mostrar el teléfono asociado a la moto cuando su estado sea Lista.

**Criterios de aceptación:**
- Muestra celular si la moto está Lista.
- No lo muestra como aviso de lista en otros estados.
- Informa si el dato de contacto falta.

**Restricciones:** Dejar para refinamiento/seguimiento en Sprint 2; consulta local en JSON.
