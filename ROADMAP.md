# ROADMAP.md

# PROJECT PLANNER — Roadmap de desarrollo

**Objetivo:** construir un MVP funcional y desplegado.  
**Estimación inicial:** 200–250 horas.  
**Estado:** en desarrollo.

---

## Fase 1 — Preparación del entorno

**Estimación: 12–15 horas**

- Crear repositorio y estructura inicial. x
- Configurar React, TypeScript y Vite. x
- Configurar Python y entorno virtual. x
- Crear backend con FastAPI. x
- Instalar y organizar dependencias. x
- Configurar variables de entorno. x
- Preparar Git y GitHub Actions. x
- Comprobar que frontend y backend arrancan correctamente. x

**Resultado:** estructura inicial funcionando y preparada para desarrollar.

## Fase 2 — Base de datos y persistencia

**Estimación: 16–20 horas**

- Preparar PostgreSQL local. x
- Configurar SQLAlchemy. x
- Configurar Alembic y primeras migraciones. x
- Diseñar los seis modelos de datos iniciales. x
- Implementar las relaciones entre modelos y las reglas de eliminación en cascada. x
- Implementar la conexión entre backend y base de datos. x
- Incorporar restricciones e índices para garantizar la integridad de los datos. x
- Comprobar el funcionamiento mediante tests. x

**Resultado:** estructura de base de datos implementada, migrada y verificada mediante pruebas. Preparada para desarrollar los servicios de persistencia de la aplicación.

## Fase 3 — Acceso y ciclo de vida de proyectos

**Estimación: 14–18 horas**

- Implementar creación de proyectos. x
- Generar claves privadas seguras. x
- Almacenar las claves mediante hash. x
- Implementar recuperación mediante clave. x
- Proteger los intentos de recuperación frente a fuerza bruta. x
- Implementar eliminación de proyectos y datos asociados. x
- Validar los principales casos de error. x

**Resultado:** el usuario puede crear, recuperar y eliminar sus proyectos sin registro tradicional.

## Fase 4 — Estructura inicial del frontend

**Estimación: 12–16 horas**

- Diseñar la estructura visual general. x
- Configurar los estilos globales, la paleta de colores y las tipografías. x
- Implementar la navegación principal y los componentes de botones. x
- Crear la estructura visual de la landing: Hero, franja de valores y etapas de planificación. x
- Completar el footer de la landing. x
- Implementar creación y recuperación de proyectos. x
- Crear la estructura visual del workspace. x
- Preparar el área de conversación y el espacio de planificación. x
- Incorporar navegación entre las cinco secciones. x
- Adaptar la estructura inicial a diferentes tamaños de pantalla. x

**Resultado:** landing completada y estructura visual del workspace implementada, con navegación y acceso integrados. Pendiente conectar sus funcionalidades con la lógica de negocio.

## Fase 5 — Servicios y planificación estructurada

**Estimación: 20–25 horas**

- Organizar la capa de servicios y la lógica de negocio del backend. x
- Implementar la consulta de información de las cinco secciones. x
- Implementar la actualización de la información estructurada. x
- Persistir y recuperar los datos de cada apartado. x
- Implementar la gestión del registro de decisiones. x
- Preparar las validaciones de los datos de planificación. x
- Garantizar la integridad de las operaciones entre proyectos y secciones. x
- Comprobar la persistencia y recuperación mediante tests. x

**Resultado:** backend capaz de gestionar la planificación estructurada de los proyectos sin depender de la IA.


## Fase 6 — Historial y gestión del contexto

**Estimación: 18–22 horas**

- Implementar la persistencia de mensajes por proyecto y sección. x
- Crear las operaciones para guardar y recuperar conversaciones. x
- Recuperar el historial correspondiente a cada sección. x
- Implementar la gestión del resumen contextual compartido. x
- Preparar la actualización del resumen a partir de la conversación. (Pendiente de Fase 7)
- Combinar información estructurada, resumen contextual y mensajes recientes. x
- Evitar enviar todo el historial al modelo en cada petición. x
- Comprobar la continuidad de las conversaciones entre sesiones. (Pendiente de integración)

**Resultado:** sistema de conversaciones persistentes y gestión de contexto preparado para alimentar al agente IA. Pendiente integrar la actualización inteligente del resumen y verificar la continuidad del flujo completo de conversación.


## Fase 7 — Integración del agente IA

**Estimación: 28–34 horas**

- Configurar Gemini API. x
- Integrar Pydantic AI. x
- Diseñar las instrucciones principales del agente. x
- Implementar el flujo de conversación. x
- Crear la herramienta `get_project_information`. x
- Conectar la herramienta con la información estructurada del proyecto. x
- Integrar el agente con el historial y el contexto compartido. x
- Gestionar preguntas, información incompleta, riesgos y contradicciones.
- Gestionar errores, límites y respuestas del proveedor. (Implementación inicial; límites por ejecución configurados y probados)
- Realizar pruebas iterativas del comportamiento. (Pruebas automatizadas completadas; pendiente validación de integración real más amplia)

**Resultado:** agente conversacional integrado en el backend, con acceso al contexto estructurado y al historial de conversación. Dispone de una herramienta de consulta de información y controles de uso por ejecución. Pendiente completar la validación del comportamiento conversacional y la integración real con Gemini.

## Fase 8 — Propuestas y autorización de cambios

**Estimación: 16–20 horas**

- Implementar la creación y persistencia de propuestas de modificación. x
- Crear la herramienta `create_change_proposal`. x
- Mostrar al usuario qué quiere cambiar el agente y por qué.
- Solicitar autorización explícita.
- Reconocer la aceptación o el rechazo de una propuesta concreta.
- Aplicar cambios únicamente después de una aceptación inequívoca.
- Actualizar la planificación y el registro de decisiones.
- Conservar el historial de decisiones sustituidas.
- Probar que las respuestas ambiguas nunca producen modificaciones.

**Resultado:** sistema inicial de propuestas implementado en el backend. El agente puede generar propuestas validadas y persistirlas como pendientes, sin modificar directamente la planificación. Pendiente implementar su presentación, autorización y aplicación controlada.

## Fase 9 — Integración completa del frontend

**Estimación: 25–32 horas**

- Implementar el chat completo.
- Enviar y recuperar mensajes mediante el backend.
- Mostrar y recuperar conversaciones anteriores.
- Conectar las cinco secciones con sus datos estructurados.
- Permitir consultar y actualizar la planificación.
- Integrar la visualización y gestión de propuestas.
- Reflejar los cambios autorizados.
- Mostrar el estado y progreso de cada sección.
- Implementar estados de carga y mensajes de error.
- Mejorar navegación y experiencia de uso.
- Revisar la adaptación a diferentes tamaños de pantalla.

**Resultado:** aplicación funcional de principio a fin desde la interfaz.

## Fase 10 — Testing y revisión general

**Estimación: 18–22 horas**

- Ampliar tests con Pytest.
- Ampliar tests con Vitest.
- Probar los flujos principales de la aplicación.
- Comprobar persistencia y recuperación.
- Revisar seguridad y validación de entradas.
- Comprobar límites y errores de Gemini.
- Probar la autorización de propuestas y la integridad de las decisiones.
- Corregir errores encontrados.
- Verificar el funcionamiento de GitHub Actions.

**Resultado:** MVP probado y con sus funcionalidades principales verificadas.

## Fase 11 — Despliegue

**Estimación: 10–14 horas**

- Preparar PostgreSQL en Neon.
- Configurar el backend en Render.
- Desplegar el frontend.
- Configurar variables de entorno y CORS.
- Comprobar conexión entre servicios.
- Verificar persistencia y funcionamiento en producción.
- Comprobar los principales flujos de la aplicación desplegada.

**Resultado:** PROJECT PLANNER desplegado y accesible públicamente.

## Fase 12 — Exportación PDF

**Estimación: 8–12 horas**

- Elegir una librería Python adecuada.
- Diseñar la estructura del documento.
- Generar el PDF a partir de la planificación.
- Incluir las fases y decisiones relevantes.
- Comprobar legibilidad y formato.

**Resultado:** el usuario puede descargar un resumen presentable de su proyecto.

La exportación PDF es deseable, pero no debe bloquear la finalización del MVP si el tiempo se complica.

---

## Fuera del MVP

Se dejan para posibles ampliaciones:

- Exportación JSON.
- Importación de proyectos.
- Búsqueda externa de información.
- Gestión avanzada de propuestas.
- Colaboración entre usuarios.
- Multiagentes.
- Generación o ejecución automática de código.

## Criterio de finalización

Consideraremos terminado el MVP cuando:

- El usuario pueda crear y recuperar proyectos.
- Pueda planificar sus proyectos mediante conversación.
- El agente consulte la información estructurada y conserve el contexto relevante.
- Las cinco secciones de planificación funcionen correctamente.
- Las modificaciones requieran autorización explícita.
- Las decisiones aprobadas queden registradas y se conserve su historial.
- Los datos y las conversaciones persistan entre sesiones.
- Se puedan eliminar proyectos y sus datos asociados.
- La aplicación esté desplegada.
- Las funcionalidades principales tengan pruebas automatizadas.

El PDF se intentará incluir si el tiempo lo permite.

---

**Este roadmap es una guía de desarrollo, no un contrato de horas. Las estimaciones podrán ajustarse cuando aparezcan dificultades técnicas reales. No se añadirán funcionalidades por el mero hecho de tener tiempo disponible.**