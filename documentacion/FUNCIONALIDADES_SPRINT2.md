# Backlog del Sprint 2 — MotoRápido

Este documento reúne las tarjetas identificadas para el Sprint 2. El prefijo **S2** en el título permite distinguirlas de las tarjetas originales del Sprint 1. Las condiciones técnicas conservan su numeración del listado del proyecto; no se presentan como requisitos funcionales nuevos.

Las historias y criterios de RF16 y RF11–RF15 corresponden a las tarjetas originales. Las nuevas tarjetas de seguimiento sirven para corregir y volver a evaluar los criterios pendientes.

## Tarjetas en el Kanban

| Título | Tarjeta |
|---|---|
| S2 — RF16 — Mostrar celular del cliente al quedar lista | [#16](https://github.com/CarlosDanielArauzSanjuan/Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos/issues/16) |
| S2 — Requisito 17 — Mensajes claros | [#23](https://github.com/CarlosDanielArauzSanjuan/Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos/issues/23) |
| S2 — Requisito 18 — Validar los datos ingresados | [#22](https://github.com/CarlosDanielArauzSanjuan/Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos/issues/22) |
| S2 — Requisito 19 — Guardar información en archivos JSON | [#21](https://github.com/CarlosDanielArauzSanjuan/Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos/issues/21) |
| S2 — Requisito 20 — Funcionar sin conexión a internet | [#20](https://github.com/CarlosDanielArauzSanjuan/Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos/issues/20) |
| S2 — Requisito 21 — Ejecutar el sistema desde la consola | [#19](https://github.com/CarlosDanielArauzSanjuan/Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos/issues/19) |
| S2 — Seguimiento RF11 — Registrar mano de obra | [#25](https://github.com/CarlosDanielArauzSanjuan/Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos/issues/25) |
| S2 — Seguimiento RF12 — Calcular valor total del servicio | [#26](https://github.com/CarlosDanielArauzSanjuan/Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos/issues/26) |
| S2 — Seguimiento RF13 — Generar reportes diarios | [#24](https://github.com/CarlosDanielArauzSanjuan/Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos/issues/24) |
| S2 — Seguimiento RF14 — Identificar motocicletas atrasadas | [#27](https://github.com/CarlosDanielArauzSanjuan/Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos/issues/27) |
| S2 — Seguimiento RF15 — Manejar usuarios y permisos | [#28](https://github.com/CarlosDanielArauzSanjuan/Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos/issues/28) |
| S2 — Sprint Review adicional — Revisión de RF11–RF15 | [#29](https://github.com/CarlosDanielArauzSanjuan/Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos/issues/29) |

## RF16 — Mostrar celular del cliente al quedar lista

**Historia:** Como trabajador, quiero consultar el celular del cliente cuando la moto esté lista, para contactarlo para la entrega.

**Funcionalidad:** Mostrar el teléfono asociado a la moto cuando su estado sea Lista.

**Criterios de aceptación:**
- Muestra celular si la moto está Lista.
- No lo muestra como aviso de lista en otros estados.
- Informa si el dato de contacto falta.

**Restricciones:** Consulta local en JSON.

**Seguimiento registrado:** La revisión del Product Owner informó que se cumplió 1 de 3 criterios. Quedó pendiente mostrar el celular cuando la moto está Lista e informar si falta el dato de contacto.

## Requisito 17 — Mensajes claros

**Historia:** Como trabajador del taller, quiero recibir mensajes claros del sistema, para saber si cada operación se completó o si debo corregir algo.

**Funcionalidad:** Informar el resultado de las operaciones y explicar los errores de forma comprensible.

**Criterios de aceptación:**
- Confirma cuando una operación termina correctamente.
- Explica qué dato falta o es inválido cuando una operación falla.
- El mensaje identifica el problema y permite entender qué corregir.
- No informa éxito cuando la operación no se guardó.

**Restricciones:** Mensajes en español, mostrados desde la consola.

## Requisito 18 — Validar los datos ingresados

**Historia:** Como trabajador del taller, quiero que el sistema valide los datos ingresados, para evitar guardar información incompleta o inválida.

**Funcionalidad:** Comprobar que los campos obligatorios estén completos y que los datos respeten el formato y rango que corresponde antes de guardarlos.

**Criterios de aceptación:**
- Rechaza campos obligatorios vacíos.
- Valida formatos definidos, incluidos los de las placas.
- Rechaza valores numéricos inválidos o fuera del rango permitido.
- Informa qué dato debe corregirse.
- No guarda el registro si falla una validación.

**Restricciones:** Validaciones ejecutadas localmente desde la consola.

## Requisito 19 — Guardar información en archivos JSON

**Historia:** Como trabajador del taller, quiero que la información se guarde en archivos JSON, para conservarla y consultarla después.

**Funcionalidad:** Persistir localmente los registros de clientes, motocicletas y órdenes de servicio.

**Criterios de aceptación:**
- Guarda clientes, motocicletas y órdenes en archivos JSON.
- Mantiene los vínculos entre clientes, motos y órdenes.
- Permite consultar los datos después de cerrar y volver a abrir el programa.
- Informa claramente si no puede leer o guardar un archivo.

**Restricciones:** Archivos locales JSON; no se utilizan bases de datos.

## Requisito 20 — Funcionar sin conexión a internet

**Historia:** Como trabajador del taller, quiero usar MotoRápido sin conexión a internet, para operar el taller aunque no haya acceso a la red.

**Funcionalidad:** Ejecutar los flujos del sistema y consultar o guardar la información local sin depender de servicios de internet.

**Criterios de aceptación:**
- Permite iniciar y usar las funciones implementadas sin conexión.
- Lee y guarda la información localmente.
- No requiere autenticación ni servicios externos para las operaciones locales.

**Restricciones:** Funcionamiento local; persistencia en archivos JSON.

## Requisito 21 — Ejecutar el sistema desde la consola

**Historia:** Como trabajador del taller, quiero usar MotoRápido desde un menú de consola, para realizar las operaciones sin una interfaz gráfica.

**Funcionalidad:** Presentar opciones en la terminal para acceder a las funciones disponibles.

**Criterios de aceptación:**
- Muestra un menú de opciones comprensible.
- Permite seleccionar las funciones implementadas desde la terminal.
- Informa cuando una opción no existe o la entrada no es válida.
- Permite volver al menú o salir del programa de forma clara.

**Restricciones:** Aplicación de consola; no utilizar interfaz gráfica ni frameworks.

## Seguimiento de RF11–RF15

Las tarjetas de seguimiento mantienen la historia, funcionalidad y criterios de aceptación de la historia original. Su propósito es corregir las observaciones de la revisión del Sprint 1 y volver a comprobar cada criterio antes de solicitar aceptación.

### Seguimiento RF11 — Registrar mano de obra

**Historia:** Como mecánico, quiero registrar trabajos y costos de mano de obra, para documentar el servicio realizado.

**Funcionalidad:** Agregar descripción del trabajo y costo a la orden.

**Criterios de aceptación:**
- Guarda descripción y valor.
- Rechaza datos incompletos o costos inválidos.
- Deja disponible el registro para el cálculo.

**Restricciones:** Datos almacenados en JSON.

### Seguimiento RF12 — Calcular valor total del servicio

**Historia:** Como Don Hernán, quiero calcular el total de una orden, para conocer cuánto debe pagar el cliente.

**Funcionalidad:** Sumar costos de repuestos y mano de obra.

**Criterios de aceptación:**
- Suma los conceptos asociados a la orden.
- Muestra el total.
- Totaliza cero si no hay conceptos.

**Restricciones:** Cálculo local con valores almacenados en JSON.

### Seguimiento RF13 — Generar reportes diarios

**Historia:** Como Don Hernán, quiero consultar un reporte diario de motos recibidas, entregadas y facturadas, para revisar la actividad del taller.

**Funcionalidad:** Filtrar órdenes por fecha y presentar esos conteos/listados.

**Criterios de aceptación:**
- Incluye registros del día seleccionado.
- Separa recibidas, entregadas y facturadas.
- Muestra cuando no hay resultados.

**Restricciones:** Acceso de Don Hernán; consulta local de JSON.

### Seguimiento RF14 — Identificar motocicletas atrasadas

**Historia:** Como Don Hernán, quiero identificar motos con más de tres días en el taller que aún no están listas, para darles seguimiento.

**Funcionalidad:** Filtrar órdenes con antigüedad mayor a tres días y estado distinto de Lista/Entregada.

**Criterios de aceptación:**
- Incluye motos que cumplen ambas condiciones.
- Excluye las que no.
- Muestra placa, días y estado.

**Restricciones:** Cálculo local con fechas guardadas en JSON.

### Seguimiento RF15 — Manejar usuarios y permisos

**Historia:** Como administrador del taller, quiero controlar el acceso según el cargo, para limitar cada función a quien corresponde.

**Funcionalidad:** Aplicar permisos: Laura registra clientes, motos y órdenes; mecánicos actualizan estados de motos asignadas; Don Hernán controla dinero y reportes.

**Criterios de aceptación:**
- Permite acciones autorizadas por rol.
- Bloquea acciones no autorizadas con mensaje claro.
- Valida usuario/rol antes de ejecutar.

**Restricciones:** Simulación local de usuarios y roles; sin frameworks ni servicios externos.

## Sprint Review adicional — Revisión de RF11–RF15

**Historia:** Como equipo Scrum, queremos realizar una revisión adicional de RF11–RF15, para verificar las correcciones y decidir si cada historia cumple sus criterios de aceptación.

**Funcionalidad:** Ejecutar las pruebas de aceptación de RF11, RF12, RF13, RF14 y RF15 con el Product Owner y registrar el resultado de cada una.

**Criterios de aceptación:**
- Revisa por separado los criterios de RF11–RF15.
- Presenta evidencia de ejecución para cada criterio.
- El Product Owner registra si cada historia se acepta o queda pendiente.
- Los errores y acuerdos quedan vinculados a las tarjetas correspondientes.
- Las historias que no cumplan permanecen abiertas para seguimiento.

**Restricciones:** Revisión basada en el programa integrado y en los criterios documentados de cada historia.

## Notas de organización

- Las tarjetas nuevas de seguimiento de RF11–RF15 y la Sprint Review adicional quedaron en Backlog con el prefijo `S2`.
- Los responsables y las prioridades de las tarjetas nuevas quedaron por definir en la planificación del equipo.
- Los requisitos 17–21 son condiciones técnicas o de calidad identificadas para el proyecto; su numeración conserva el listado original.
