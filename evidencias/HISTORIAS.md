# Proyecto_SCRUM_WilchezDiego_MarinoGeraldin_OrtegaSantiago_ArauzCarlos
integrantes y roles :
geraldin Natalia Mariño Sepulveda -> Product Owner
Carlos Daniel Arauz Sanjuan ->  scrum Master
Santiago Ortega -> desarrollador
Diego Mauricio Wilchez Rojas -> desarrollador 

### Visión del proyecto

La idea de MotoRápido es crear un programa que ayude a Don Hernán a organizar mejor la información de su taller de motos. Queremos dejar atrás los apuntes en cuadernos y tener todo más ordenado en un solo lugar.

Con este programa se podrán registrar los clientes y sus motocicletas, crear órdenes de servicio y consultar cómo va la reparación de una moto usando su placa.

Así, Don Hernán y sus trabajadores podrán llevar un mejor control del taller, ahorrar tiempo, evitar confusiones y brindar un mejor servicio a sus clientes.

## Funcionalidades identificadas – MotoRápido

El sistema MotoRápido tendrá las siguientes funcionalidades para ayudar a Don Hernán y a sus trabajadores a organizar mejor el taller:

1. **Registrar clientes:** permitir guardar los datos de cada cliente, como nombre, número de cédula y número de celular.

2. **Registrar motocicletas:** guardar la información de cada moto, incluyendo placa, marca, modelo y kilometraje.

3. **Validar placas:** comprobar que las placas tengan el formato colombiano correspondiente, por ejemplo ABC12D.

4. **Evitar placas repetidas:** impedir que se registre una motocicleta si su placa ya se encuentra guardada en el sistema.

5. **Crear órdenes de servicio:** registrar cada motocicleta que ingresa al taller y el motivo por el cual necesita reparación o mantenimiento.

6. **Asignar mecánicos:** permitir asignar cada motocicleta a uno de los tres mecánicos del taller.

7. **Actualizar estados de reparación:** permitir cambiar el estado de cada motocicleta según el avance del trabajo:
   - Recibida.
   - En diagnóstico.
   - En reparación.
   - Lista.
   - Entregada.

8. **Consultar motocicletas por placa:** buscar una moto utilizando su placa para conocer el estado de su reparación.

9. **Consultar el historial de servicios:** revisar los trabajos y servicios que se le han realizado anteriormente a cada motocicleta.

10. **Registrar repuestos:** guardar los repuestos utilizados durante la reparación de cada motocicleta.

11. **Registrar mano de obra:** registrar los trabajos realizados por los mecánicos y sus respectivos costos.

12. **Calcular el valor total del servicio:** sumar los costos de los repuestos y la mano de obra para conocer cuánto debe pagar el cliente.

13. **Generar reportes diarios:** mostrar la información de las motocicletas recibidas, entregadas y facturadas durante el día.

14. **Identificar motocicletas atrasadas:** mostrar las motos que llevan más de tres días en el taller y todavía no están listas.

15. **Manejar usuarios y permisos:** permitir que cada trabajador tenga acceso únicamente a las funciones que corresponden a su cargo:
   - Laura puede registrar clientes, motocicletas y órdenes de servicio.
   - Los mecánicos pueden actualizar los estados de las motocicletas que tienen asignadas.
   - Don Hernán puede controlar el dinero y consultar los reportes.

16. **Mostrar el celular del cliente cuando la moto esté lista:** permitir consultar el número de contacto del cliente cuando su motocicleta termine la reparación.

17. **Mostrar mensajes claros:** informar cuando una operación se realice correctamente o cuando ocurra algún error.

18. **Validar los datos ingresados:** comprobar que la información esté completa y sea correcta antes de guardarla.

19. **Guardar información en archivos JSON:** almacenar los datos de clientes, motocicletas y órdenes de servicio en archivos JSON para conservar la información y poder consultarla después.

20. **Funcionar sin conexión a internet:** permitir utilizar el programa sin necesidad de estar conectado a internet.

21. **Funcionar desde la consola:** desarrollar el programa para que los trabajadores puedan utilizarlo mediante un menú de opciones en la terminal, sin necesidad de una interfaz gráfica.

### Condiciones técnicas del proyecto

- Lenguaje de programación: Python.
- Almacenamiento de información: archivos JSON.
- Ejecución: consola o terminal.
- Funcionamiento: sin conexión a internet.
- No utilizar bases de datos ni frameworks.

### HISTORIAS DE USUARIO PROPUESTAS – MOTORÁPIDO

ÉPICA 1. Registro de clientes y motocicletas
HU01. Registrar clientes
Historia de usuario:

Como Laura, quiero registrar los datos de los clientes para mantener organizada su información y relacionarla con las motocicletas que ingresan al taller.

Criterios de aceptación:
- El sistema debe permitir registrar nombre, cédula y número de celular.
- No debe permitir guardar datos obligatorios incompletos.
- Debe validar que la información tenga un formato aceptable.
- No debe permitir registrar dos clientes con la misma cédula.
- Debe mostrar mensajes claros cuando los datos sean incorrectos.
- Debe confirmar cuando el registro sea exitoso.
- La información debe conservarse al cerrar y abrir nuevamente el programa.
Prioridad: Alta.
Estimación: 3 puntos.
HU02. Registrar motocicletas
Historia de usuario:

Como Laura, quiero registrar las motocicletas de los clientes para identificar correctamente los vehículos que ingresan al taller.

Criterios de aceptación:
- Debe permitir registrar placa, marca, modelo y kilometraje de llegada.
- Debe relacionar la motocicleta con un cliente previamente registrado.
- No debe permitir placas duplicadas.
- No debe permitir guardar información obligatoria incompleta.
- El kilometraje debe ser numérico e igual o mayor que cero.
- Debe confirmar cuando la motocicleta sea registrada.
- La información debe conservarse después de cerrar el programa.
Prioridad: Alta.
Estimación: 5 puntos.
Dependencia: HU01.
HU03. Validar placas
Historia de usuario:

Como Laura, quiero que el sistema valide el formato de las placas para evitar errores y registros incorrectos de las motocicletas.

Criterios de aceptación:
- Debe validar el formato de placa indicado como ejemplo en el proyecto: ABC12D.
- Debe comprobar tres letras, dos números y una letra final.
- Debe rechazar placas con caracteres o posiciones incorrectas.
- Debe informar cuando la placa no cumpla el formato establecido.
- No debe permitir registrar placas duplicadas.
- La validación debe realizarse antes de guardar la motocicleta.
Prioridad: Alta.
Estimación: 3 puntos.
Dependencia: HU02.
ÉPICA 2. Gestión de órdenes de servicio
HU04. Crear órdenes de servicio
Historia de usuario:

Como Laura, quiero crear órdenes de servicio para registrar los trabajos que se realizarán en cada motocicleta que ingresa al taller.

Criterios de aceptación:
- Debe permitir seleccionar una motocicleta previamente registrada.
- Debe registrar el motivo del ingreso y la fecha de entrada.
- Debe permitir asignar la motocicleta a uno de los tres mecánicos.
- La orden debe iniciar con el estado "Recibida".
- Debe relacionar la orden con la motocicleta correspondiente.
- Debe conservar la información para futuras consultas.
- No debe permitir crear órdenes para motocicletas inexistentes.
- Debe confirmar cuando la orden sea creada correctamente.
Prioridad: Alta.
Estimación: 5 puntos.
Dependencias: HU01 y HU02.
HU05. Consultar el estado de una motocicleta
Historia de usuario:

Como Laura, quiero buscar una motocicleta por su placa para consultar su estado y comunicarle al cliente cómo va el servicio.

Criterios de aceptación:
- Debe permitir buscar una motocicleta mediante su placa.
- Debe mostrar la placa y el estado actual.
- Debe reconocer los estados: recibida, diagnóstico, reparación, lista y entregada.
- Si tiene una orden activa, debe mostrar su estado.
- Si ya fue entregada, debe informar que el servicio figura como entregado.
- Si la placa no existe, debe mostrar un mensaje informativo.
- La consulta no debe modificar los registros.
Prioridad: Alta.
Estimación: 3 puntos.
Dependencias: HU02 y HU04.
HU06. Actualizar el estado de una motocicleta
Historia de usuario:

Como mecánico, quiero actualizar el estado de las motocicletas que tengo asignadas para mantener informada a Laura sobre el avance del servicio.

Criterios de aceptación:
- Debe manejar los estados: recibida, diagnóstico, reparación, lista y entregada.
- Debe permitir identificar las motocicletas asignadas a cada mecánico.
- Cada mecánico solamente debe modificar el estado de las motocicletas que tiene asignadas.
- Debe guardar el nuevo estado seleccionado.
- Debe confirmar cuando la actualización sea exitosa.
- Debe impedir modificaciones de motocicletas no asignadas al mecánico.
- Los cambios deben conservarse al cerrar y abrir nuevamente el programa.
Prioridad: Alta.
Estimación: 5 puntos.
Dependencias: HU04 y definición de permisos.

Observación: Las reglas específicas para impedir o permitir saltos entre estados deben ser acordadas por el Product Owner y el equipo.
ÉPICA 3. Control de trabajos y cobros
HU07. Registrar repuestos utilizados
Historia de usuario:

Como Don Hernán, quiero registrar los repuestos utilizados en cada orden para llevar el control de los materiales y sus costos.

Criterios de aceptación:
- Debe permitir registrar el nombre del repuesto.
- Debe registrar la cantidad utilizada y el precio por unidad.
- Debe calcular el costo multiplicando cantidad por precio unitario.
- Los repuestos deben quedar relacionados con su orden.
- La cantidad debe ser mayor que cero.
- El precio no debe ser negativo.
- Debe conservar la información registrada.
Prioridad: Media.
Estimación: 3 puntos.
Dependencia: HU04.
HU08. Registrar mano de obra
Historia de usuario:

Como Don Hernán, quiero registrar el valor de la mano de obra de cada servicio para llevar el control de los cobros realizados.

Criterios de aceptación:
- Debe permitir registrar el valor de la mano de obra.
- El valor debe quedar asociado a la orden correspondiente.
- No debe permitir valores negativos.
- Debe confirmar cuando el registro sea exitoso.
- Debe informar cuando el valor no sea válido.
- Debe conservar la información al cerrar el programa.
Prioridad: Media.
Estimación: 3 puntos.
Dependencia: HU04.
HU09. Calcular el total de una orden
Historia de usuario:

Como Don Hernán, quiero que el sistema calcule el total de cada orden para conocer cuánto se debe cobrar por el servicio realizado.

Criterios de aceptación:
- Debe sumar el valor de la mano de obra y el costo de los repuestos.
- Debe tener en cuenta la cantidad y el precio unitario de cada repuesto.
- Debe mostrar el total correspondiente a la orden consultada.
- El cálculo debe actualizarse cuando cambien los valores registrados.
- No debe mezclar valores de órdenes diferentes.
- Si faltan conceptos por registrar, debe calcular con los valores disponibles sin inventar importes.
Prioridad: Media.
Estimación: 3 puntos.
Dependencias: HU07 y HU08.
HU10. Consultar el control de cobros
Historia de usuario:

Como Don Hernán, quiero consultar la información de los cobros de las órdenes para llevar el control del dinero del taller.

Criterios de aceptación:
- Debe permitir consultar los valores asociados a las órdenes.
- La información debe estar disponible únicamente para Don Hernán.
- Debe mostrar los totales calculados de cada orden.
- No debe mezclar información de diferentes servicios.
- Si no existen cobros registrados, debe mostrar un mensaje informativo.
Prioridad: Media.
Estimación: 5 puntos.
Dependencias: HU08 y HU09.
ÉPICA 4. Consultas e informes del taller
HU11. Consultar historial de servicio
Historia de usuario:

Como Don Hernán, quiero consultar el historial de servicio de una motocicleta por su placa para conocer los trabajos que se le han realizado anteriormente.

Criterios de aceptación:
- Debe permitir buscar una motocicleta mediante su placa.
- Debe mostrar las órdenes de servicio anteriores.
- Debe mostrar los trabajos realizados cuando estén registrados.
- Debe identificar a qué servicio corresponde cada registro.
- Si no existen registros anteriores, debe informar al usuario.
- El historial debe corresponder únicamente a la motocicleta consultada.
Prioridad: Media.
Estimación: 5 puntos.
Dependencias: HU02 y HU04.
HU12. Generar informe diario
Historia de usuario:

Como Don Hernán, quiero consultar un informe diario para conocer el movimiento del taller y el total facturado.

Criterios de aceptación:
- Debe mostrar la cantidad de motocicletas recibidas durante el día consultado.
- Debe mostrar la cantidad de motocicletas entregadas durante ese día.
- Debe mostrar el total facturado correspondiente a la fecha.
- Los registros deben corresponder a la fecha del informe.
- La información debe estar disponible únicamente para Don Hernán.
- No debe generar datos ficticios cuando no existan movimientos.
Prioridad: Media.
Estimación: 5 puntos.
Dependencias: HU04, HU06 y HU09.
HU13. Identificar motocicletas atrasadas
Historia de usuario:

Como Don Hernán, quiero identificar las motocicletas que llevan más de tres días en el taller y todavía no están listas para revisar los trabajos pendientes.

Criterios de aceptación:
- Debe utilizar la fecha de ingreso para calcular los días transcurridos.
- Debe identificar las motocicletas que llevan más de tres días en el taller.
- Debe excluir las motocicletas listas o entregadas.
- Debe mostrar la placa y el estado actual.
- Si no hay motocicletas atrasadas, debe mostrar un mensaje informativo.
- El cálculo debe utilizar la fecha actual del sistema.
Prioridad: Media.
Estimación: 3 puntos.
Dependencias: HU04 y HU06.
ÉPICA 5. Control de acceso y funcionamiento del sistema
HU14. Controlar permisos de los usuarios
Historia de usuario:

Como Don Hernán, quiero que cada trabajador tenga permisos según su función para proteger la información del taller.

Criterios de aceptación:
- Laura debe poder registrar clientes, motocicletas y órdenes.
- Laura debe poder consultar el estado de las motocicletas.
- Los mecánicos solamente deben modificar el estado de las motocicletas asignadas.
- Don Hernán debe poder consultar los cobros y los informes.
- El sistema debe respetar los permisos establecidos.
- Debe impedir acciones que no correspondan a la función del trabajador.
- Debe mostrar un mensaje claro cuando se intente realizar una acción no autorizada.
Prioridad: Media.
Estimación: 5 puntos.
Dependencia: Definición de roles, permisos y mecanismo de identificación.

Observación: La entrevista no especifica cómo se identificarán los trabajadores. El Product Owner y el equipo deben acordar ese mecanismo antes de comprometer esta historia.
ÉPICA 6. Solicitud adicional posterior al Sprint 1
HU15. Mostrar el celular del cliente cuando la motocicleta esté lista
Historia de usuario:

Como Laura, quiero visualizar el número de celular del cliente cuando su motocicleta esté lista para poder comunicarle que ya puede recogerla.

Criterios de aceptación:
- Cuando una motocicleta cambie al estado "Lista", debe mostrar el número de celular del cliente relacionado.
- Debe mostrar la placa de la motocicleta correspondiente.
- El número debe pertenecer al cliente relacionado con esa motocicleta.
- Si no existe un número registrado, debe mostrar un mensaje informativo.
- No debe mostrar el número de celular de otro cliente.
Prioridad: Alta.
Estimación: 3 puntos.
Estado: Nueva solicitud posterior al Sprint 1.
Planificación propuesta: Sprint 2, pendiente de aprobación.

### COMENTARIOS A LAS HISTORIAS 

El día 16 de diciembre de 2026, se revisó el tablero Kanban del proyecto MotoRápido en GitHub Projects, donde mis compañeros registraron y organizaron las diferentes actividades necesarias para el desarrollo y seguimiento del proyecto.

- Revisión del Product Owner – RF02 Registrar motocicletas

Revisé la historia RF02 y me parece que está bien planteada. Se entiende qué información se debe guardar de la motocicleta y cómo se debe asociar con un cliente. También están claros los criterios para evitar errores al momento del registro.

Resultado de la revisión: Conforme. Puede continuar con el desarrollo.

- Revisión del Product Owner – RF01 Registrar clientes

Revisé la historia de usuario RF01 y me parece que está bien planteada. Se entiende lo que se necesita hacer, la información que se debe registrar está clara y los criterios de aceptación están completos.

Resultado de la revisión: Conforme. Puede continuar con el desarrollo.

- Revisión del Product Owner – RF14 Identificar motocicletas atrasadas

Revisé la historia y me parece que está bien definida. Se entiende que el sistema debe identificar las motocicletas que llevan más de tres días en el taller y que todavía no están listas. También están claros los datos que debe mostrar para hacerles seguimiento.

Resultado de la revisión: Conforme. Puede continuar con el desarrollo.

- Revisión del Product Owner – RF03 Validar formato de placas

Revisé la historia y me parece que está bien. Se entiende que el sistema debe revisar que las placas de las motos estén escritas correctamente, siguiendo el formato colombiano. También está claro que debe avisar si una placa está mal escrita antes de guardarla.

Resultado de la revisión: Conforme. La historia está clara y puede continuar con el desarrollo.


- Revisión del Product Owner – RF08 Consultar motocicleta por placa

Revisé la historia y me parece que está bien. Se entiende que el trabajador debe poder buscar una moto escribiendo su placa y ver en qué estado se encuentra. También está claro que, si la placa no aparece, el sistema debe avisar y no cambiar ningún dato.

Resultado de la revisión: Conforme. La historia está clara y puede continuar con el desarrollo.

- Revisión del Product Owner – RF07 Actualizar estado de reparación

Revisé la historia y me parece que está bien. Se entiende que el mecánico debe poder cambiar el estado de las motos que tiene asignadas, según el avance del trabajo. También está claro que el sistema debe guardar los cambios y avisar si ocurre algún error.

Resultado de la revisión: Conforme. La historia está clara y puede continuar con el desarrollo.

- Revisión del Product Owner – RF06 Asignar mecánico

Revisé la historia y me parece que está bien. Se entiende que Laura debe poder escoger a uno de los tres mecánicos para que se encargue de una moto. También está claro que el sistema debe guardar quién quedó a cargo y no permitir asignaciones a órdenes que no existen.

Resultado de la revisión: Conforme. La historia está clara y puede continuar con el desarrollo.

- Revisión del Product Owner – RF04 Evitar placas duplicadas

Revisé la historia y me parece que está bien. Se entiende que el sistema debe revisar si una placa ya está registrada antes de guardar una moto nueva. Si la placa ya existe, debe avisar y no permitir que se registre otra vez.

Resultado de la revisión: Conforme. La historia está clara y puede continuar con el desarrollo.

- Revisión del Product Owner – RF09 Consultar historial de servicios

Revisé la historia y me parece que está bien. Se entiende que el trabajador debe poder buscar una moto y mirar qué arreglos o trabajos le han hecho antes, en qué fechas y por qué la llevaron al taller. También está claro que el sistema debe avisar si la moto no tiene servicios registrados.

Resultado de la revisión: Conforme. Todo está claro y puede continuar con el desarrollo.

-  Revisión del Product Owner – RF10 Registrar repuestos utilizados

Revisé la historia y me parece que está bien. Se entiende que el mecánico debe anotar qué repuestos utilizó en la reparación, cuántos usó y cuánto costaron. Así se puede saber cuánto se gastó en los repuestos y sumarlo al valor total del servicio.

Resultado de la revisión: Conforme. La historia está clara y puede continuar con el desarrollo.

- Revisión del Product Owner – RF16 Mostrar celular del cliente al quedar lista

Revisé la historia y me parece que está bien. Se entiende que, cuando una moto esté lista, el trabajador debe poder ver el celular del cliente para avisarle que ya puede pasar a recogerla. También queda claro que el número no debe mostrarse como aviso de moto lista si todavía está en otro estado.

Como esta historia está programada para el Sprint 2, puede quedar pendiente para ese sprint.

Resultado de la revisión: Conforme. La historia está clara y puede continuar su seguimiento para el Sprint 2.

- Revisión del Product Owner – RF03 Validar formato de placas

Revisé la historia y me parece que está bien. Se entiende que el sistema debe revisar que las placas de las motos estén escritas correctamente, siguiendo el formato indicado: tres letras, dos números y una letra al final. También queda claro que debe avisar si una placa está mal escrita antes de guardar la moto.

Resultado de la revisión: Conforme. La historia está clara y puede continuar con el desarrollo.

-  Revisión del Product Owner – RF05 Crear órdenes de servicio

Revisé la historia RF05 y me parece que está bien. Se entiende que Laura debe poder crear una orden cuando llega una motocicleta al taller, guardando el motivo por el que ingresa y la fecha. También están claros los requisitos para que la orden quede relacionada con una moto registrada y no se guarde si faltan datos.

Resultado de la revisión: Conforme. Puede continuar con el desarrollo.

### NOTA IMPORTANTE 

Durante la revisión de las historias de usuario, se encontraron algunos aspectos que podían mejorarse. Por esta razón, dejé comentarios y sugerencias en GitHub para que mis compañeros pudieran tenerlos en cuenta y realizar los ajustes necesarios antes o durante el desarrollo.

A continuación, se presentan las historias que tuvieron observaciones y las recomendaciones realizadas en cada una.

- Revisión del Product Owner – RF13 Generar reportes diarios

Revisé la historia y me parece que está clara en cuanto a las motos que se recibieron y se entregaron. Pero creo que hace falta agregar que el reporte también debe mostrar cuánto dinero se facturó en total durante el día, no solamente cuántas órdenes se facturaron.

Resultado de la revisión: Necesita ese pequeño ajuste antes de aprobarla.

- Revisión del Product Owner – RF12 Calcular valor total del servicio

Revisé la historia y me parece que está bien planteada. Se entiende que el sistema debe sumar el costo de los repuestos y la mano de obra para saber cuánto debe pagar el cliente. Solo sería bueno aclarar que el total debe actualizarse si se agregan o cambian los valores de la orden.

Resultado de la revisión: Conforme, con esa aclaración para tener en cuenta durante el desarrollo.

- Revisión del Product Owner – RF11 Registrar mano de obra

Revisé la historia y me parece que está bien planteada. Se entiende que el mecánico debe registrar qué trabajo realizó y cuánto cuesta. Solo sería bueno aclarar que ese valor debe quedar guardado en la orden correspondiente para que después se pueda incluir en el total que debe pagar el cliente.

Resultado de la revisión: Conforme, con esa aclaración para tener en cuenta durante el desarrollo.

- Revisión del Product Owner – RF15 Manejar usuarios y permisos

Revisé la historia y me parece que está bien planteada. Se entiende qué funciones puede realizar cada persona según su cargo. Sin embargo, sería bueno aclarar cómo se va a identificar a cada usuario dentro del programa para que los permisos funcionen correctamente.

Resultado de la revisión: Conforme en general, pero queda pendiente aclarar la identificación de los usuarios.

 ###  EVIDENCIAS FOTOGRÁFICAS

## Evidencia 1. Creación de la reunión

![Creación de la reunión](evidencias%20fotograficas/evidencia%20de%20la%20creacion%20de%20la%20reunion%20en%20mit.png.png)

## Evidencia 2. Comentarios en Kanban

![Comentarios Kanban](evidencias%20fotograficas/evidencia-comentarios-kanban.png%20%282%29.jpeg)

## Evidencia 3. Comentarios en Kanban

![Comentarios Kanban](evidencias%20fotograficas/evidencia-comentarios-kanban.png.jpeg)