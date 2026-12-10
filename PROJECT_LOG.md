# PROJECT_LOG.md

# PROJECT PLANNER — Development Log

## v0.1 — 17/11/2026

### Estado inicial
Planificación conceptual completada. Desarrollo todavía no iniciado.

### Hitos alcanzados
- Definición del propósito y funcionamiento de PROJECT PLANNER.
- Diseño de las cinco fases de planificación.
- Definición del comportamiento y las capacidades del agente IA.
- Decisión sobre persistencia del historial, planificación y contexto.
- Selección y aprobación del stack tecnológico.
- Definición del MVP, sus prioridades y funcionalidades excluidas.
- Diseño del sistema de acceso mediante clave privada.

### Documentación
- `PROJECT_SPEC.md` — Primera versión creada (v0.1).
- `PROJECT_LOG.md` — Primera versión creada (v0.1).

### Próximo paso
Elaborar el roadmap de implementación y comenzar el desarrollo.

---

## Sesión 1 — 18/11/2026

### Hitos alcanzados
- Inicialización del repositorio y configuración del frontend con React, TypeScript y Vite.
- Preparación del backend con Python y FastAPI.
- Configuración del entorno virtual y las dependencias iniciales.
- Configuración de GitHub Actions para comprobar frontend y backend.
- Preparación de PostgreSQL 17 mediante Docker Compose, con volumen persistente.
- Instalación de SQLAlchemy, Psycopg y python-dotenv.
- Conexión entre Python y PostgreSQL verificada correctamente.

### Commits realizados
- `7584678` — Inicialización del frontend y backend.
- `1bc63a1` — Configuración inicial de GitHub Actions.
- `feat: configure PostgreSQL and database connection` — Configuración de PostgreSQL y conexión desde Python.

### Estado al finalizar la sesión
- Fase 1 — Preparación del entorno: tareas principales completadas. Pendiente verificar la ejecución de GitHub Actions en GitHub.
- Fase 2 — Base de datos y persistencia: PostgreSQL y conexión desde Python configurados. Pendiente SQLAlchemy declarativo, Alembic y modelos de datos.

### Próximo paso
Configurar Alembic y comenzar a definir los modelos de datos de la aplicación.


---

## Sesión 2 — 19/11/2026

### Hitos alcanzados
- Configuración de SQLAlchemy y gestión de sesiones de base de datos.
- Configuración de Alembic y creación de la migración inicial.
- Diseño e implementación de los seis modelos de datos y sus relaciones.
- Creación de las seis tablas en PostgreSQL.
- Configuración de las relaciones y eliminación en cascada.
- Implementación de la creación de proyectos con sus cinco secciones iniciales.
- Generación de claves privadas seguras y almacenamiento mediante hash SHA-256.
- Implementación de la recuperación de proyectos mediante clave privada.
- Implementación de la autenticación mediante la dependencia `get_current_project`.
- Implementación de la consulta del proyecto autenticado.
- Implementación de la eliminación de proyectos.
- Verificación de la eliminación en cascada de los datos relacionados en PostgreSQL.
- Comprobación de los principales casos de autenticación: credenciales válidas, ausentes e incorrectas.

### Commits realizados
- `28ed8fb` — Implementación de los modelos iniciales y migración.
- `eb2990d` — Gestión de sesiones de base de datos.

### Estado al finalizar la sesión
- Fase 1 — Preparación del entorno: tareas principales completadas. Pendiente verificar la ejecución de GitHub Actions en GitHub.
- Fase 2 — Base de datos y persistencia: SQLAlchemy, Alembic, modelos, migraciones y operaciones básicas completados. Pendientes los tests automatizados.
- Fase 3 — Acceso y ciclo de vida de proyectos: creación, recuperación, autenticación y eliminación implementadas. Pendientes protección frente a fuerza bruta, validaciones adicionales y pruebas automatizadas.

### Próximo paso
Preparar una base de datos independiente para tests e implementar las primeras pruebas automatizadas con Pytest.

---

## Sesión 3 — 22/11/2026

### Hitos alcanzados
- Preparación de una base de datos independiente para las pruebas automatizadas.
- Configuración de Pytest y creación de fixtures compartidas para los tests.
- Implementación de pruebas para la conexión a la base de datos y la creación de tablas.
- Implementación de pruebas para la creación, recuperación y eliminación de proyectos.
- Comprobación de la autenticación, validación de claves y eliminación en cascada.
- Verificación de la protección frente a intentos repetidos de acceso.
- Incorporación de límites de solicitudes mediante SlowAPI en los endpoints de acceso, consulta y eliminación de proyectos.
- Ejecución satisfactoria de los tests del backend: 17 pruebas superadas.
- Limpieza de los componentes y estilos iniciales de la plantilla de Vite.
- Verificación del frontend mediante compilación y análisis estático, ambos sin errores.

### Commits realizados
- `test: add backend tests and rate limiting` — Tests automatizados del backend y protección frente a solicitudes excesivas.

### Estado al finalizar la sesión
- Fase 1 — Preparación del entorno: completada.
- Fase 2 — Base de datos y persistencia: completada.
- Fase 3 — Acceso y ciclo de vida de proyectos: completada.
- Fase 4 — Estructura inicial del frontend: iniciada. Plantilla inicial de Vite limpiada. Pendiente desarrollar la interfaz de la aplicación.

### Próximo paso
Comenzar el diseño de la estructura visual general del frontend y desarrollar la pantalla de bienvenida.

## Sesión 4 — 25/11/2026

### Hitos alcanzados
- Configuración de Tailwind CSS v4 mediante el plugin de Vite.
- Instalación de Lucide React para los iconos de la interfaz.
- Definición de los estilos globales, paleta de colores y tipografías.
- Implementación de la navegación principal y los componentes de botones.
- Desarrollo del Hero de la landing, con ilustración, presentación y tarjetas de acceso.
- Creación de `HeroValueStrip` con cuatro elementos visuales.
- Creación de `PlanningPipeline` con las cinco etapas de planificación del proyecto.
- Ajustes de colores, fondos, espaciado y distribución responsive.
- Definición de la distribución final de la landing, manteniendo el flujo natural de desplazamiento sin forzar una altura de pantalla completa.

### Estado al finalizar la sesión
- Fase 1 — Preparación del entorno: completada.
- Fase 2 — Base de datos y persistencia: completada.
- Fase 3 — Acceso y ciclo de vida de proyectos: completada.
- Fase 4 — Estructura e interfaz inicial del frontend: en desarrollo. Landing visual implementada. Pendiente continuar con la interfaz del workspace.

### Próximo paso
Comenzar el desarrollo visual del workspace: navegación lateral, panel de planificación y panel de conversación con el agente IA.


---

## Sesión 5 — 26/11/2026

### Hitos alcanzados
- Finalización visual de la landing, incluyendo el footer y los últimos ajustes de diseño.
- Incorporación de la textura cartográfica como recurso visual de la sección de planificación.
- Instalación de Axios y creación del cliente HTTP centralizado.
- Configuración de la URL del backend mediante variables de entorno.
- Integración de la creación de proyectos con el endpoint del backend.
- Implementación del modal de presentación de la clave privada, con opción para copiarla y advertencia sobre su pérdida.
- Almacenamiento temporal de la clave de acceso en sessionStorage.
- Integración de la recuperación de proyectos mediante clave privada.
- Verificación de la autenticación mediante el endpoint de consulta del proyecto.
- Configuración de CORS en FastAPI para permitir la comunicación entre frontend y backend.
- Compilación de producción del frontend completada correctamente.

### Commits realizados
- `4d55265` — Finalización visual de la landing.
- `0ce8218` — Integración del frontend con la API de proyectos.

### Estado al finalizar la sesión
- Fase 1 — Preparación del entorno: completada.
- Fase 2 — Base de datos y persistencia: completada.
- Fase 3 — Acceso y ciclo de vida de proyectos: completada.
- Fase 4 — Estructura e interfaz inicial del frontend: landing completada y creación y recuperación de proyectos conectadas con el backend. Pendiente desarrollar el workspace.

### Próximo paso
Comenzar el desarrollo visual del workspace: navegación lateral, panel de planificación y panel de conversación con el agente IA.

---

## Sesión 6 — 27/11/2026

### Hitos alcanzados
- Implementación de la navegación entre la landing y el workspace mediante React Router.
- Protección de la ruta del workspace mediante la clave privada del proyecto.
- Verificación de la creación, recuperación y persistencia del acceso al workspace tras recargar la página.
- Desarrollo de la primera versión visual del workspace con identidad victoriana y cartográfica.
- Implementación de la sidebar con navegación entre las cinco secciones de planificación.
- Desarrollo de la cabecera dinámica de sección y del área central de conversación con el agente.
- Adaptación responsive del workspace para escritorio, tablet y dispositivos móviles, incluyendo menú lateral desplegable.
- Personalización de fondos, tipografías, colores, elementos decorativos y barra de desplazamiento.
- Modificación del modelo `Message` para asociar cada mensaje tanto a un proyecto como a una sección, permitiendo historiales de conversación independientes.
- Configuración de las relaciones ORM entre `ProjectSection` y `Message`.
- Creación y aplicación de la migración Alembic `7413fbe06e4c`.
- Verificación de la estructura de `messages` en PostgreSQL, incluyendo claves foráneas e índices.
- Ajuste del límite de solicitudes de `GET /projects/me` para evitar errores durante la navegación y recarga del workspace.
- Actualización de los tests para reflejar el comportamiento actual del endpoint.
- Ejecución satisfactoria de los tests del backend: 17 pruebas superadas.

### Estado al finalizar la sesión
- Fase 1 — Preparación del entorno: completada.
- Fase 2 — Base de datos y persistencia: completada, con la estructura inicial de conversaciones por sección implementada. Pendiente desarrollar la persistencia de mensajes y contexto.
- Fase 3 — Acceso y ciclo de vida de proyectos: completada.
- Fase 4 — Estructura e interfaz del frontend: landing completada y primera versión visual del workspace implementada. Navegación y acceso integrados.
- Fase 5 — Agente IA y planificación: pendiente de implementación.

### Próximo paso
Continuar con la implementación de la persistencia de conversaciones por sección y el contexto compartido del proyecto, preparando la integración posterior del agente IA.

### Commits realizados
Pendientes de registrar.

---

## Sesión 7 — 30/11/2026

### Hitos alcanzados

- Revisión y consolidación de los seis modelos de datos y sus relaciones ORM.
- Verificación de las claves foráneas compuestas entre mensajes, decisiones y secciones, garantizando la integridad entre proyectos.
- Incorporación de restricciones `CHECK` en PostgreSQL para garantizar que los campos JSONB de `ProjectSection` y `ChangeProposal` almacenen objetos JSON.
- Creación y aplicación de la migración Alembic `0877859bc4e6`.
- Verificación de las nuevas restricciones directamente en PostgreSQL.
- Ampliación de los tests de `ChangeProposal` y `ProjectSection` para comprobar el rechazo de valores JSON que no sean objetos mediante SQL directo.
- Revisión de las relaciones, restricciones, índices, valores por defecto y reglas de eliminación en cascada.
- Revisión de la configuración del motor SQLAlchemy, la fábrica de sesiones y el ciclo de vida de las sesiones por petición.
- Comprobación de la sincronización entre modelos y esquema de base de datos mediante `alembic check`.
- Ejecución satisfactoria de la suite completa del backend: 36 pruebas superadas.

### Estado al finalizar la sesión

- Fase 1 — Preparación del entorno: completada.
- Fase 2 — Base de datos y persistencia: estructura de datos, relaciones, migraciones y configuración de sesiones revisadas y verificadas. Persistencia de mensajes, decisiones, contexto y propuestas preparada a nivel de modelos.
- Fase 3 — Acceso y ciclo de vida de proyectos: completada.
- Fase 4 — Estructura e interfaz del frontend: landing completada y primera versión visual del workspace implementada. Navegación y acceso integrados.
- Fase 5 — Agente IA y planificación: pendiente de implementación.

### Próximo paso

Comenzar la implementación de la capa de servicios y la lógica de negocio que conectará la persistencia con el futuro agente IA basado en Pydantic AI y Gemini.

### Commits realizados

Pendientes de registrar.

---

## Sesión 8 — 01/12/2026

### Hitos alcanzados

- Creación de los schemas Pydantic para validar la información estructurada de las cinco secciones de planificación.
- Definición y validación de las estructuras del roadmap, incluyendo fases, tareas, hitos y estados.
- Organización de la capa de servicios del backend mediante módulos independientes.
- Implementación del servicio de planificación (`planning.py`), con operaciones para consultar las cinco secciones, recuperar toda la planificación y actualizar su contenido mediante validación y combinación de cambios.
- Implementación del servicio de decisiones (`decisions.py`), incluyendo consulta, creación y sustitución de decisiones, conservando el historial de las anteriores.
- Implementación del servicio de contexto (`context.py`), con operaciones para recuperar y guardar el resumen contextual compartido.
- Mantenimiento de la gestión transaccional fuera de los servicios, dejando el control de las operaciones y los commits a la capa que las coordine.
- Incorporación de tests específicos para los servicios de planificación, decisiones y contexto.
- Verificación de la integridad de las operaciones entre proyectos y secciones.
- Ejecución satisfactoria de la suite completa del backend: 97 pruebas superadas.

### Estado al finalizar la sesión

- Fase 1 — Preparación del entorno: completada.
- Fase 2 — Base de datos y persistencia: completada. Estructura de datos y relaciones preparadas para las funcionalidades de la aplicación.
- Fase 3 — Acceso y ciclo de vida de proyectos: completada.
- Fase 4 — Estructura e interfaz del frontend: landing completada y primera versión visual del workspace implementada. Pendiente completar su integración funcional.
- Fase 5 — Servicios y planificación estructurada: completada.
- Fase 6 — Historial y gestión del contexto: iniciada parcialmente. Se ha adelantado el servicio básico de gestión del resumen contextual, pero queda pendiente la gestión de conversaciones y la construcción del contexto combinado.

### Próximo paso

Continuar con la Fase 6, comenzando por el servicio de mensajes y las operaciones para guardar y recuperar conversaciones por proyecto y sección.

### Commits realizados

Pendientes de registrar.


## Sesión 9 — 08/12/2026

### Hitos alcanzados

- Implementación del servicio de mensajes (`messages.py`), con operaciones para guardar mensajes y recuperar el historial de conversaciones por proyecto y sección.
- Validación de los roles de los mensajes y comprobación de la pertenencia de las secciones al proyecto correspondiente.
- Ampliación del servicio de contexto (`context.py`) con la función `build_agent_context()`, encargada de construir el contexto combinado que recibirá el futuro agente.
- Definición del contexto estructurado siguiendo el orden de planificación: Project Definition, Feasibility, Technical Design, Scope & MVP y Roadmap. Cada sección recibe la información estructurada disponible hasta su posición en el flujo.
- Incorporación del resumen contextual compartido del proyecto al contexto del agente.
- Incorporación de los últimos 20 mensajes de la conversación correspondiente a la sección activa.
- Optimización de la recuperación de mensajes para que PostgreSQL devuelva directamente los más recientes, manteniendo el orden cronológico.
- Ampliación de los tests de contexto y mensajes para verificar los límites, el orden, la separación entre proyectos y secciones y los casos de error.
- Ejecución satisfactoria de la suite completa del backend: **118 pruebas superadas**.
- Inicio de la Fase 7: incorporación de `pydantic-ai-slim[google]` y `pydantic-settings` como dependencias del backend.
- Creación de `config.py` para centralizar la configuración del proyecto y cargar las variables de entorno desde el `.env` situado en la raíz.
- Adaptación de `database.py` para utilizar la configuración centralizada mediante `pydantic-settings`.
- Configuración de `GEMINI_API_KEY` en el entorno local, manteniendo la clave fuera del repositorio.
- Comprobación de que Pydantic AI puede comunicarse correctamente con la API de Gemini mediante una petición real.
- Prueba inicial de `gemini-3.8-flash`, que devolvió errores `503 UNAVAILABLE` de forma persistente durante las pruebas.
- Selección de `gemini-3.5-flash-lite` como modelo de desarrollo tras comprobar que responde correctamente.
- Verificación de los límites gratuitos disponibles en Google AI Studio para ambos modelos. Se mantiene el uso exclusivo del nivel gratuito, sin habilitar facturación.
- Nueva ejecución satisfactoria de la suite completa del backend tras los cambios de configuración: **118 pruebas superadas**.

### Estado al finalizar la sesión

- Fase 1 — Preparación del entorno: completada.
- Fase 2 — Base de datos y persistencia: completada.
- Fase 3 — Acceso y ciclo de vida de proyectos: completada.
- Fase 4 — Estructura e interfaz del frontend: landing completada y primera versión visual del workspace implementada. Pendiente completar su integración funcional.
- Fase 5 — Servicios y planificación estructurada: completada.
- Fase 6 — Historial y gestión del contexto: implementada parcialmente. Persistencia y recuperación de mensajes, gestión del resumen compartido y construcción del contexto combinado completadas y probadas. Pendiente la actualización inteligente del resumen, que se abordará al integrar el agente IA, y la verificación de continuidad del flujo completo entre sesiones.
- Fase 7 — Integración del agente IA: iniciada. Configuración de Gemini API, dependencias, variables de entorno y conexión real con `gemini-3.5-flash-lite` completadas y verificadas. Pendiente la integración del agente en la aplicación, sus instrucciones, herramientas y flujo de conversación.

### Próximo paso

Continuar con la Fase 7, integrando Pydantic AI en el backend y creando el agente inicial. A continuación, diseñar sus instrucciones y conectar progresivamente el agente con el contexto y la persistencia ya implementados.

### Commits realizados

- `feat: implement message persistence and agent context` — implementación de persistencia de mensajes y construcción del contexto del agente.
- `feat: configure Gemini API integration` — configuración centralizada, dependencias e integración inicial con Gemini.

Ambos commits quedan registrados localmente, pendientes de push al finalizar la sesión.


## Sesión 10 — 09/12/2026

### Hitos alcanzados

- Creación del paquete `agents` y del módulo `planner.py` para centralizar la definición del agente principal.
- Configuración del agente mediante Pydantic AI y Gemini, utilizando `gemini-3.5-flash-lite` como modelo de desarrollo.
- Definición de las instrucciones generales del agente: conversación progresiva, asesoramiento crítico y constructivo, tratamiento de información incierta, continuidad contextual y autorización explícita antes de proponer cambios.
- Primera prueba real satisfactoria del agente, verificando su capacidad para responder en español y comenzar una conversación de planificación.
- Creación de los schemas `ConversationRequest` y `ConversationResponse` para validar las solicitudes de conversación y estructurar las respuestas.
- Implementación del servicio `conversation.py`, encargado de recuperar el contexto del proyecto, convertir el historial almacenado a mensajes nativos de Pydantic AI y coordinar la interacción con el agente.
- Separación de las operaciones de lectura de contexto, llamada al proveedor de IA y persistencia de mensajes, evitando mantener una transacción de escritura abierta durante la llamada externa.
- Implementación de la persistencia conjunta del mensaje del usuario y la respuesta del agente, con rollback si falla alguna de las operaciones.
- Validación de las respuestas del agente para evitar almacenar contenido vacío o inválido.
- Incorporación del endpoint autenticado `POST /projects/me/conversation` para enviar mensajes al agente desde el backend.
- Implementación de tests unitarios del servicio de conversación y tests del nuevo endpoint, utilizando mocks para evitar llamadas innecesarias a Gemini.
- Verificación de la gestión de errores, autenticación, persistencia, recuperación del historial y rollback ante fallos.
- Ejecución satisfactoria de la suite completa del backend: **128 pruebas superadas, 0 fallidas y 2 warnings de deprecación de SlowAPI**.
- Actualización de `PROJECT_SPEC.md` a la versión 0.3, incorporando el comportamiento conversacional progresivo y las reglas de actuación del agente.

### Estado al finalizar la sesión

- Fase 1 — Preparación del entorno: completada.
- Fase 2 — Base de datos y persistencia: completada.
- Fase 3 — Acceso y ciclo de vida de proyectos: completada.
- Fase 4 — Estructura e interfaz del frontend: landing y primera versión visual del workspace implementadas. Pendiente completar su integración funcional.
- Fase 5 — Servicios y planificación estructurada: completada.
- Fase 6 — Historial y gestión del contexto: persistencia y construcción del contexto combinado implementadas y probadas. Pendiente la actualización inteligente del resumen y verificar la continuidad del flujo completo.
- Fase 7 — Integración del agente IA: integración inicial completada. Agente configurado, instrucciones definidas, servicio de conversación y endpoint implementados y probados. Pendientes las herramientas del agente, la actualización inteligente del resumen contextual y completar la integración y validación del flujo conversacional.

### Próximo paso

Continuar con la Fase 7, incorporando las herramientas del agente para consultar la información estructurada del proyecto y preparar propuestas de cambios. Posteriormente, implementar la actualización inteligente del resumen contextual y verificar la continuidad del flujo completo.

### Commits realizados

- `8b4ddf3` — `feat: integrate planner agent conversation flow`.

El commit funcional queda registrado localmente. La documentación de la sesión y la actualización de la especificación se registrarán en un commit independiente.


---

## Sesión 11 — 10/12/2026

### Hitos alcanzados

- Incorporación de `PlannerDependencies` para proporcionar al agente acceso controlado a la sesión de base de datos y al identificador del proyecto.
- Implementación de la herramienta `get_project_information`, que permite al agente consultar una sección concreta o recuperar toda la información estructurada del proyecto.
- Implementación de la herramienta `create_change_proposal`, que permite generar propuestas de modificación sin alterar directamente la planificación.
- Registro e integración de ambas herramientas en `planner_agent` mediante Pydantic AI.
- Creación de `proposal_schemas.py` para validar la estructura de las propuestas y restringir las secciones y los campos disponibles.
- Implementación del servicio de propuestas, con validación de los valores propuestos mediante los schemas de planificación y serialización de estructuras anidadas a JSON.
- Verificación de que las propuestas se almacenan con estado `pending` y requieren aceptación posterior para modificar la planificación.
- Incorporación de límites de uso por ejecución mediante `UsageLimits`: máximo de 3 solicitudes al modelo, 2 llamadas a herramientas, 2.000 tokens de salida y 12.000 tokens totales.
- Revisión del ciclo transaccional del servicio de conversación y de la dependencia de autenticación `get_current_project`, comprobando que la transacción de lectura se cierra antes de realizar la llamada externa a Gemini.
- Ampliación de los tests de conversación para verificar que los límites de uso se transmiten correctamente a Pydantic AI.
- Ampliación de los tests de herramientas y propuestas para comprobar su ejecución, validación, aislamiento entre proyectos y persistencia.
- Ejecución satisfactoria de la suite completa del backend: **139 pruebas superadas, 0 fallidas y 2 warnings de deprecación de SlowAPI**.

### Estado al finalizar la sesión

- Fase 1 — Preparación del entorno: completada.
- Fase 2 — Base de datos y persistencia: completada.
- Fase 3 — Acceso y ciclo de vida de proyectos: completada.
- Fase 4 — Estructura e interfaz del frontend: landing y primera versión visual del workspace implementadas. Pendiente completar su integración funcional.
- Fase 5 — Servicios y planificación estructurada: completada.
- Fase 6 — Historial y gestión del contexto: persistencia de mensajes, resumen contextual compartido y construcción del contexto combinado implementados y probados. Pendiente la actualización inteligente del resumen y verificar la continuidad del flujo completo entre sesiones.
- Fase 7 — Integración del agente IA: agente Gemini integrado con el servicio de conversación, contexto del proyecto y herramientas para consultar información y crear propuestas de cambio. Límites de consumo por ejecución configurados y probados. Pendiente validar el comportamiento conjunto mediante una prueba de integración real con Gemini y completar la actualización inteligente del resumen contextual.

### Próximo paso

Realizar una prueba de integración controlada con Gemini para verificar el funcionamiento conjunto del agente, sus herramientas y la generación de propuestas. Posteriormente, abordar la actualización inteligente del resumen contextual y continuar con la integración funcional del frontend.

### Commits realizados

Pendientes de registrar.

*Este documento recoge los principales hitos del camino de desarrollo, no cada cambio o tarea individual.*