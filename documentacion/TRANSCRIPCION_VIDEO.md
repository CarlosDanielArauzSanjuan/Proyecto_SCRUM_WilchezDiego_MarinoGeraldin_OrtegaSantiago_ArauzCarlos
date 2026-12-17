# Transcripción del video de sustentación — MotoRápido

**Duración:** 11 minutos y 40 segundos  
**Video:** [Proyecto Scrum Campusland MotoRápido](https://youtu.be/UijhNcmUXIY)


**[00:00] Carlos Arauz — Scrum Master:** Hola, somos el equipo de MotoRápido. En este video les contamos qué hicimos durante el proyecto, cómo nos repartimos el trabajo y las tareas, y qué cosas quedaron pendientes dentro de este proyecto con Scrum.

**[00:16] Geraldin Natalia Mariño Sepúlveda — Product Owner:** Buenos días, mi nombre es Geraldin Natalia Mariño Sepúlveda. En el proyecto MotoRápido, mi rol es Product Owner. Mis funciones son representar las necesidades del cliente, organizar las funcionalidades del sistema, establecer prioridades y verificar que el producto responda a las necesidades del taller. El Product Owner se enfoca en qué necesita el producto.

**[00:38] Diego Mauricio Wilchez Rojas — Desarrollador:** Buenos días, mi nombre es Diego Mauricio Wilchez Rojas. En este caso, mi rol es desarrollador. Me encargo del código y de aplicar las funcionalidades que se definen junto con el Product Owner y el cliente.

**[00:49] Santiago Ortega Salazar — Desarrollador:** Buen día, mi nombre es Santiago Ortega Salazar. Tengo el rol de desarrollador. Me encargo de desarrollar el código y procurar que cumpla sus funciones.

**[00:59] Carlos Arauz — Scrum Master:** Soy Carlos Arauz. Fui el Scrum Master. Me encargué de facilitar las reuniones, hacer seguimiento a los impedimentos y ayudar a organizar el trabajo del equipo mediante reuniones y actas. También utilizamos el tablero Kanban en GitHub Projects.

**[01:19] Geraldin — Product Owner:** Les voy a contar un poco en qué consistía este proyecto y qué nos llevó a realizarlo. Don Hernán tenía un taller de motos y llevaba el control de los clientes, las motocicletas y las reparaciones en un cuaderno. Esto le generaba varios problemas: las hojas se podían perder o mojar, y a veces era difícil entender la letra. Además, los clientes llamaban constantemente para preguntar si sus motos ya estaban listas. Don Hernán no siempre sabía qué mecánico tenía asignada cada motocicleta y, al final del día, no sabía cuánto había facturado.

**[01:54] Geraldin — Product Owner:** Ahora les voy a contar cuál es la visión de nuestro proyecto. La idea de MotoRápido es crear un programa que ayude a Don Hernán a organizar mejor la información del taller. Como comenté, queríamos dejar atrás los apuntes en cuadernos y tener todo en un solo lugar. Con este programa se pueden registrar clientes y motocicletas, crear órdenes de servicio y consultar información usando la placa de la moto. Así, Don Hernán y sus trabajadores pueden llevar un mejor control del taller. También identificamos 21 funcionalidades.

**[02:32] Geraldin — Product Owner:** Las funcionalidades son: registrar clientes; registrar motocicletas; validar placas; evitar placas repetidas; crear órdenes de servicio; asignar mecánicos; actualizar estados de reparación; consultar motocicletas por placa; consultar el historial de servicio; registrar repuestos; registrar mano de obra; calcular el valor total del servicio; generar reportes diarios; identificar motocicletas atrasadas; manejar usuarios y permisos; mostrar el celular del cliente cuando la moto está lista; mostrar mensajes claros; validar los datos ingresados; guardar información en archivos JSON; funcionar sin conexión a internet; y funcionar desde la consola.

Realizamos seis épicas, divididas en diferentes historias. Por eso creamos un tablero Kanban para organizar mejor el trabajo.

**[03:16] Geraldin — Product Owner:** El tablero tiene tres columnas: Por hacer, En progreso y Hecho. Priorizamos primero las necesidades que permiten comenzar a organizar el taller: registrar clientes y motos, crear órdenes y consultar o actualizar los estados. Por ejemplo, aquí podemos ver la tarjeta RF01, “Registrar clientes”. La historia dice: “Como Laura, quiero registrar nombre, cédula y celular de los clientes para relacionarlos con sus motocicletas”. La funcionalidad es guardar los datos del cliente. Sus criterios de aceptación incluyen solicitar nombre, cédula y celular; no guardar campos obligatorios incompletos; no permitir cédulas duplicadas; y confirmar el registro o informar claramente el error.

**[04:05] Geraldin — Product Owner:** También debe conservar los datos al reiniciar el programa, usando JSON. Las restricciones son Python, consola, JSON y funcionamiento sin internet. Después de que los compañeros nos mostraron la ejecución, revisamos la historia y se cumplieron sus cinco criterios. Por eso obtuvo 5 de 5, es decir, 100 %.

**[04:30] Carlos — Scrum Master:** En el Daily Scrum compartimos brevemente qué había avanzado, qué seguía y qué impedimentos necesitaban atención. En la reunión del 16 de diciembre estuvimos Geraldin, Diego y yo. Santiago no pudo asistir por asuntos familiares. Diego y Santiago ya habían terminado sus partes del código, Geraldin había revisado las historias y todavía faltaba integrar las ramas para probar el programa completo.

En la Sprint Planning definimos el objetivo y el alcance del Sprint 1. Acordamos trabajar las funcionalidades RF01 a RF15. Santiago se encargó de RF01 a RF08 y Diego, de RF09 a RF16. RF16 quedó para refinamiento antes de comprometerla en el sprint. Geraldin revisó los criterios de aceptación y yo facilité la reunión y organicé los acuerdos en el tablero.

En la Sprint Review revisamos el programa después de integrar las ramas y ejecutarlo. El avance fue positivo, aunque encontramos errores en los cálculos, en el uso de `replace`, en la indexación y en algunas validaciones. La revisión de las tarjetas mostró que RF11 y RF12 necesitaban correcciones; RF14 y RF15 cumplieron sus criterios. También quedó una observación conceptual pendiente en RF13.

Por último, fui registrando los impedimentos para darles seguimiento. Al principio, las ramas separadas impedían probar el programa integrado.

**[05:51] Diego — Desarrollador:** Para el código y el programa que pidió Don Hernán, se realizó una Sprint Planning en la que planeamos qué funcionalidades se iban a implementar. Había 21 en total y, junto con mi compañero Santiago, también desarrollador, nos las distribuimos así: él realizó las primeras ocho y yo trabajé de la RF09 a la RF16. Las funcionalidades 17 a 21 quedaron planteadas para el Sprint Planning 2. En cuanto al código, al consultar los cobros se presentó un error.

**[06:31] Diego — Desarrollador:** Ese error no nos permitía ingresar los valores necesarios para cobrar ni consultar los valores de los repuestos y otros servicios del taller. Por eso, no se pudo implementar esa opción ni otras que dependían de esos valores.

**[06:45] Santiago — Desarrollador:** Vamos a ejecutar el programa. La primera funcionalidad es registrar clientes. El sistema solicita el nombre, la cédula y el celular. Voy a ingresar los datos para guardarlos correctamente. También tenemos que confirmar que el registro quedó guardado en el archivo JSON. Vamos a la opción de clientes y aquí vemos el registro.

El sistema también exige que los datos estén completos. Volvemos a la opción 1 e ingresamos datos incompletos. El sistema indica que el celular y el número de cédula no son válidos.

La funcionalidad número 2 es registrar una motocicleta. Solicita la placa, la marca, el modelo y el kilometraje.

**[07:59] Santiago — Desarrollador:** La motocicleta quedó registrada. Vamos al archivo JSON de motos y aquí aparece. También verificamos que el kilometraje sea numérico. Al intentar registrar otra vez la misma placa, el sistema indica que ya existe una motocicleta registrada con esa placa.

La opción 3 es consultar una motocicleta por placa. Ingresamos la placa y vemos los datos: placa, marca, modelo, kilometraje y cédula del propietario. Si ingresamos una placa que no existe, el sistema informa que no encuentra una motocicleta con esa placa. Ahora vamos a crear una orden de servicio.

**[08:47] Santiago — Desarrollador:** Ingresamos nuevamente la placa de la motocicleta y el motivo de ingreso al taller: cambio de aceite. La orden queda registrada con la placa, el motivo, la fecha de ingreso y el estado inicial “Recibida”. También queda guardada en el archivo JSON de órdenes.

**[08:52] Santiago — Desarrollador:** En mi retrospectiva, comenté que trabajé en las funcionalidades que me correspondían. Como no pude asistir al Daily, vi la importancia de que el avance también quedara claro en el tablero.

**[09:18] Diego — Desarrollador:** En la retrospectiva hablamos de algunas dificultades de funcionamiento. Santiago y yo, que estábamos encargados de desarrollar el código, trabajábamos en ramas separadas. Por eso no podíamos saber si el código funcionaba en conjunto hasta hacer el merge e integrar las ramas. También tuvimos una dificultad con la documentación y el Scrum Master, lo que nos retrasó un poco en la entrega del código.

**[09:52] Geraldin — Product Owner:** Como Product Owner, considero que durante este primer sprint trabajamos en equipo y mantuvimos una buena comunicación para responder a las necesidades de Don Hernán.

**[10:00] Carlos — Scrum Master:** Desde mi rol, vi que el Kanban nos ayudó a organizar las historias y los pendientes. También noté que algunos avances y commits no quedaron vinculados a sus tarjetas y que el código seguía en ramas separadas cuando se hizo el Daily. Una mejora era registrar cada avance con su evidencia y revisar la integración antes de dar una historia por aceptada. En general, el trabajo del grupo fue aceptable.

**[10:25] Geraldin — Product Owner:** Al finalizar el Sprint 1, Don Hernán hizo una solicitud: cuando una motocicleta estuviera lista, quería que apareciera el número de celular del cliente. Como Product Owner, me encargué de convertir esta petición en una historia de usuario y definir sus criterios de aceptación y demás detalles.

**[10:43] Geraldin — Product Owner:** Para el Sprint 2 dejamos planificadas las funcionalidades pendientes de la 17 a la 21: mostrar mensajes claros, validar los datos ingresados, guardar la información en archivos JSON y funcionar sin conexión a internet, entre otras cosas. También incluimos la nueva solicitud. Organizamos estas actividades para dar seguimiento al trabajo: primero atender los compromisos pendientes del Sprint 1 y después continuar con las mejoras del sistema.

La planificación quedó organizada por días y responsabilidades. Cada rol mantiene su función: los desarrolladores se encargan de programar, el Scrum Master coordina y yo, como Product Owner, reviso las historias. Es importante aclarar que el Sprint 2 quedó planificado, pero no desarrollado.

**[11:24] Carlos — Scrum Master:** En general, ese fue el recorrido del equipo: lo que acordamos, cómo planificamos y trabajamos, cómo revisamos el incremento y qué quedó pendiente. Muchas gracias por su atención.
