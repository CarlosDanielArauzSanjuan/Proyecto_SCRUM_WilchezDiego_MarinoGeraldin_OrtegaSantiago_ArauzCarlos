# Requisitos funcionales — MotoRápido

Este documento organiza las funcionalidades RF01–RF16 y la entrevista a Don Hernán. Las prioridades y la planificación por sprint deben ser confirmadas por Geraldin como Product Owner junto con el equipo; Los roles nombrados son usuarios del taller, no integrantes del equipo Scrum.

## Épica 1 — Registro de clientes, motocicletas y órdenes

### RF01 — Registrar clientes · Pendiente de priorizar · Laura
**Historia:** Como Laura, quiero registrar los datos de los clientes, para mantener organizada su información y relacionarla con sus motocicletas.

**Funcionalidad:** Guardar nombre, cédula y celular de cada cliente.

**Criterios de aceptación:**
- Solicita nombre, cédula y celular.
- No guarda el cliente si falta un dato obligatorio.
- No permite registrar dos clientes con la misma cédula.
- Confirma cuando el registro se realiza correctamente e informa claramente si los datos no son válidos.
- Conserva el registro al cerrar y abrir nuevamente el programa.

**Restricciones:** Uso desde consola; almacenamiento persistente en JSON y funcionamiento sin internet.

### RF02 — Registrar motocicletas · Pendiente de priorizar · Laura
**Historia:** Como Laura, quiero registrar las motocicletas de los clientes, para identificar los vehículos que ingresan al taller.

**Funcionalidad:** Guardar placa, marca, modelo y kilometraje de llegada, asociando la motocicleta con un cliente registrado.

**Criterios de aceptación:**
- Solicita placa, marca, modelo y kilometraje.
- Permite relacionar la moto con un cliente previamente registrado.
- No guarda datos obligatorios incompletos.
- Rechaza kilometrajes que no sean numéricos o sean menores que cero.
- Confirma el registro y conserva la información al reiniciar el programa.

**Restricciones:** Uso desde consola; almacenamiento en JSON y funcionamiento sin internet.

### RF03 — Validar formato de placas · Pendiente de priorizar · Laura
**Historia:** Como Laura, quiero que el sistema valide el formato de la placa, para evitar registros incorrectos de motocicletas.

**Funcionalidad:** Comprobar que la placa tenga el formato indicado en el proyecto: tres letras, dos números y una letra final, por ejemplo ABC12D.

**Criterios de aceptación:**
- Acepta placas con tres letras, dos números y una letra final.
- Rechaza placas con longitud, caracteres u orden diferentes.
- Informa claramente cuando el formato es inválido.
- Valida la placa antes de guardar la motocicleta.

**Restricciones:** Aplicar el formato de ejemplo especificado en el enunciado.

### RF04 — Evitar placas duplicadas · Pendiente de priorizar · Laura
**Historia:** Como Laura, quiero que el sistema impida registrar una placa ya existente, para evitar duplicar motocicletas.

**Funcionalidad:** Comparar la nueva placa con las motocicletas guardadas antes de registrarla.

**Criterios de aceptación:**
- No guarda una motocicleta cuya placa ya esté registrada.
- Informa claramente que la placa ya existe.
- Permite guardar una placa válida que no esté registrada.

**Restricciones:** La comprobación se realiza sobre los datos persistidos.

### RF05 — Crear órdenes de servicio · Pendiente de priorizar · Laura
**Historia:** Como Laura, quiero crear órdenes de servicio para las motocicletas que ingresan, para dejar registrado el motivo de reparación o mantenimiento.

**Funcionalidad:** Crear una orden relacionada con una motocicleta, con el motivo de ingreso y la fecha de entrada.

**Criterios de aceptación:**
- Permite seleccionar una motocicleta previamente registrada.
- Registra el motivo y la fecha de entrada.
- Inicia la orden con estado “Recibida”.
- No permite crear la orden para una motocicleta inexistente.
- Conserva la orden al cerrar y abrir el programa.

**Restricciones:** Uso desde consola; almacenamiento en JSON.

### RF06 — Asignar mecánico a una orden · Pendiente de priorizar · Laura
**Historia:** Como Laura, quiero asignar cada motocicleta a uno de los tres mecánicos, para saber quién se encarga de su servicio.

**Funcionalidad:** Asociar una orden o motocicleta con uno de los tres mecánicos del taller.

**Criterios de aceptación:**
- Permite seleccionar uno de los tres mecánicos.
- La asignación queda asociada a la orden o motocicleta correcta.
- Informa si no se ha seleccionado un mecánico válido.
- Conserva la asignación al reiniciar el programa.

**Restricciones:** Los nombres o identificadores de los mecánicos deben definirse por el equipo si son necesarios para el sistema.

## Épica 2 — Seguimiento de reparaciones

### RF07 — Actualizar estado de reparación · Pendiente de priorizar · Mecánico
**Historia:** Como mecánico, quiero actualizar el estado de las motocicletas que tengo asignadas, para informar el avance del servicio.

**Funcionalidad:** Cambiar el estado entre “Recibida”, “En diagnóstico”, “En reparación”, “Lista” y “Entregada”.

**Criterios de aceptación:**
- Permite seleccionar un estado de la lista definida.
- Guarda el nuevo estado en la orden correcta.
- Confirma la actualización o informa si el estado no es válido.
- Conserva el estado después de cerrar y volver a abrir el programa.

**Restricciones:** La entrevista indica que cada mecánico actualiza las motos asignadas a él. Si se implementan permisos, el mecanismo para identificar al usuario queda por acordar.

### RF08 — Consultar motocicleta por placa · Pendiente de priorizar · Laura
**Historia:** Como Laura, quiero buscar una motocicleta por su placa, para informar al cliente el estado de su reparación.

**Funcionalidad:** Buscar una moto y mostrar su estado actual.

**Criterios de aceptación:**
- Permite ingresar una placa para buscarla.
- Muestra la motocicleta y su estado actual.
- Si no encuentra la placa, muestra un mensaje informativo.
- La consulta no modifica la información guardada.

**Restricciones:** Consulta sobre la información guardada por el sistema.

### RF09 — Consultar historial de servicios · Pendiente de priorizar · Don Hernán
**Historia:** Como Don Hernán, quiero consultar por placa los servicios anteriores de una motocicleta, para saber qué trabajos se le han realizado.

**Funcionalidad:** Mostrar las órdenes previas y los trabajos registrados para la motocicleta consultada.

**Criterios de aceptación:**
- Busca la motocicleta por placa.
- Muestra las órdenes o servicios anteriores asociados a esa moto.
- Si no existe historial, informa que no hay registros.
- No mezcla servicios de otras motocicletas.

**Restricciones:** El historial depende de que las órdenes y trabajos se hayan registrado.

## Épica 3 — Repuestos, mano de obra y cobros

### RF10 — Registrar repuestos utilizados · Pendiente de priorizar · Don Hernán
**Historia:** Como Don Hernán, quiero registrar los repuestos usados en una orden, para controlar los materiales y sus costos.

**Funcionalidad:** Guardar nombre del repuesto, cantidad y precio unitario asociados a una orden.

**Criterios de aceptación:**
- Registra nombre, cantidad y precio por unidad.
- Calcula el costo del repuesto multiplicando cantidad por precio unitario.
- Rechaza cantidades menores o iguales a cero y precios negativos.
- Asocia el repuesto a la orden correcta.
- Conserva la información registrada.

**Restricciones:** Los registros se almacenan en JSON y se relacionan con una orden.

### RF11 — Registrar mano de obra · Pendiente de priorizar · Don Hernán
**Historia:** Como Don Hernán, quiero registrar el costo de la mano de obra de una orden, para llevar el control del cobro del servicio.

**Funcionalidad:** Guardar el valor de mano de obra asociado a la orden correspondiente.

**Criterios de aceptación:**
- Permite registrar el valor de mano de obra.
- No acepta valores negativos.
- Asocia el valor con la orden correcta.
- Informa si el valor ingresado no es válido.
- Conserva el registro.

**Restricciones:** El costo se guarda con la información de la orden.

### RF12 — Calcular total del servicio · Pendiente de priorizar · Don Hernán
**Historia:** Como Don Hernán, quiero que el sistema calcule el total de una orden, para saber cuánto debe pagar el cliente.

**Funcionalidad:** Sumar el costo de los repuestos y la mano de obra de una orden.

**Criterios de aceptación:**
- Suma la mano de obra y los costos de repuestos de esa orden.
- Considera cantidad por precio unitario para cada repuesto.
- No mezcla valores de órdenes diferentes.
- Si faltan valores, calcula con los registrados, sin inventar importes.

**Restricciones:** El total depende de los registros asociados a la orden.

### RF13 — Consultar cobros de órdenes · Pendiente de priorizar · Don Hernán
**Historia:** Como Don Hernán, quiero consultar los cobros asociados a las órdenes, para controlar el dinero del taller.

**Funcionalidad:** Mostrar los costos y totales registrados por orden.

**Criterios de aceptación:**
- Permite consultar los valores asociados a las órdenes.
- Muestra el total calculado de cada orden.
- Informa cuando no hay cobros registrados.
- No mezcla cobros de diferentes órdenes.

**Restricciones:** Según la entrevista, Don Hernán consulta la información de dinero.

## Épica 4 — Informes y control del taller

### RF14 — Generar informe diario · Pendiente de priorizar · Don Hernán
**Historia:** Como Don Hernán, quiero consultar un informe diario, para conocer cuántas motos entraron, cuántas se entregaron y cuánto se facturó.

**Funcionalidad:** Resumir movimientos y facturación de una fecha.

**Criterios de aceptación:**
- Muestra la cantidad de motos recibidas en la fecha consultada.
- Muestra la cantidad de motos entregadas en esa fecha.
- Muestra el total facturado correspondiente a esa fecha.
- No inventa movimientos cuando no hay registros.

**Restricciones:** Los datos del informe deben corresponder a la fecha consultada.

### RF15 — Identificar motocicletas atrasadas · Pendiente de priorizar · Don Hernán
**Historia:** Como Don Hernán, quiero identificar las motos que llevan más de tres días en el taller y aún no están listas, para revisar los trabajos pendientes.

**Funcionalidad:** Comparar fecha de ingreso, fecha actual y estado de la motocicleta.

**Criterios de aceptación:**
- Identifica las motos con más de tres días desde el ingreso.
- Excluye las que estén “Lista” o “Entregada”.
- Muestra placa y estado actual.
- Informa cuando no hay motos atrasadas.

**Restricciones:** El cálculo usa la fecha del sistema y las fechas registradas.

## Épica 5 — Solicitud de cambio posterior al Sprint 1

### RF16 — Mostrar celular cuando la moto esté lista · Pendiente de priorizar · Laura
**Historia:** Como Laura, quiero ver el celular del cliente cuando su motocicleta quede lista, para avisarle que puede recogerla.

**Funcionalidad:** Al cambiar el estado de la moto a “Lista”, mostrar la placa y el celular del cliente relacionado.

**Criterios de aceptación:**
- Al quedar la motocicleta en estado “Lista”, muestra su placa y el celular de su cliente.
- Muestra el número perteneciente al cliente asociado a esa motocicleta.
- Si no hay celular registrado, informa que falta el dato.
- No muestra el celular de otro cliente.

**Restricciones:** Solicitud recibida al terminar el Sprint 1. Debe incorporarse al Product Backlog mediante refinamiento; el Product Owner y el equipo deciden en qué sprint atenderla.

