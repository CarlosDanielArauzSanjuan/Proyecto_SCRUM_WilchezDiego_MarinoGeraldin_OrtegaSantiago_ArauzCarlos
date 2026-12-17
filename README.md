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