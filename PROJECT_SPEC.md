# PROJECT PLANNER

# Especificación del proyecto — PROJECT_SPEC.md

**Versión:** 0.3
**Estado:** Desarrollo en curso
**Última actualización:** 09/12/2026

---

## 1. Visión general

### 1.1. Descripción

PROJECT PLANNER es una aplicación web que permite transformar una idea de software en un proyecto definido, analizado y planificado mediante la colaboración con un agente de inteligencia artificial.

El usuario trabaja con el agente mediante una conversación. Este le ayuda a desarrollar los distintos aspectos del proyecto, identificar problemas, evaluar alternativas y tomar decisiones fundamentadas.

La información se organiza en una planificación estructurada y persistente que constituye la referencia principal del proyecto.

PROJECT PLANNER es una herramienta de asesoramiento: el agente no sustituye el criterio del usuario ni toma decisiones autónomas.

### 1.2. Problema y solución

Planificar un proyecto de software requiere definir el problema, evaluar su viabilidad, elegir tecnologías, diseñar una arquitectura, establecer el alcance y organizar el desarrollo.

Las herramientas conversacionales genéricas pueden proporcionar asesoramiento, pero no necesariamente mantienen una planificación organizada y persistente.

PROJECT PLANNER combina la conversación con IA y una estructura de planificación que permite consultar, desarrollar y modificar progresivamente un proyecto.

### 1.3. Usuarios potenciales

Está orientado a personas que tienen una idea de software y necesitan ayuda para convertirla en un proyecto viable:

- Desarrolladores principiantes e independientes.
- Estudiantes de informática.
- Personas que desarrollan proyectos personales.
- Pequeños equipos que necesitan estructurar una idea.

No se limita a proyectos comerciales ni exige conocimientos técnicos avanzados.

### 1.4. Objetivos y principios

- Facilitar la definición y planificación de proyectos de software.
- Ofrecer asesoramiento técnico mediante IA.
- Identificar riesgos, contradicciones y carencias.
- Mantener una planificación estructurada y persistente.
- Conservar el contexto entre sesiones.
- Permitir que el usuario controle todas las decisiones.
- Evitar información inventada y distinguir hechos de estimaciones.
- Mantener una aplicación sencilla, segura y sin complejidad innecesaria.

---

## 2. Viabilidad

### 2.1. Recursos y presupuesto

Proyecto desarrollado individualmente, utilizando:

- Ordenador personal para desarrollo y pruebas.
- GitHub para control de versiones.
- Servicios gratuitos para despliegue y persistencia.
- API de un proveedor de modelos de lenguaje.

**Presupuesto objetivo: 0 €.**

El MVP deberá funcionar con tecnologías y servicios gratuitos. La integración de IA estará condicionada por las cuotas y limitaciones del proveedor, sin depender de servicios de pago.

### 2.2. Estimación temporal

- MVP: 200–250 horas.
- Mejoras y pulido opcionales: 30–50 horas adicionales.

Son estimaciones orientativas, no compromisos obligatorios. El desarrollo priorizará la calidad del núcleo funcional.

### 2.3. Viabilidad técnica y riesgos

El proyecto utiliza tecnologías adecuadas para una aplicación web con persistencia e integración de IA.

Los principales retos técnicos son:

- Gestión del contexto y las conversaciones.
- Recuperación de información relevante.
- Generación de respuestas estructuradas.
- Aplicación controlada de modificaciones.
- Gestión de errores y límites del proveedor.
- Protección del acceso mediante claves privadas.

También se tendrán en cuenta las posibles limitaciones de las cuotas gratuitas, la disponibilidad del hosting, los errores del modelo y las condiciones de tratamiento de datos del proveedor de IA.

El agente deberá reconocer la incertidumbre y comunicar sus limitaciones cuando no disponga de información suficiente.

---

## 3. Diseño técnico

### 3.1. Stack tecnológico

| Componente | Tecnología |
|---|---|
| Frontend | React, TypeScript y Vite |
| Estilos | Tailwind CSS |
| Backend | Python y FastAPI |
| Base de datos | PostgreSQL |
| ORM | SQLAlchemy |
| Migraciones | Alembic |
| Proveedor de IA | Gemini API |
| Framework de agentes | Pydantic AI |
| Testing backend | Pytest |
| Testing frontend | Vitest |
| Despliegue | Render y Neon |
| CI/CD | GitHub Actions |

Las dependencias y versiones concretas se mantienen en los archivos de configuración del proyecto.

### 3.2. Arquitectura

La aplicación seguirá una arquitectura cliente-servidor, sin microservicios.

**Frontend**
- Interfaz y navegación.
- Conversación con el agente.
- Consulta de la planificación.
- Visualización y autorización de propuestas.
- Exportación de documentos.

**Backend**
- API y lógica de negocio.
- Gestión de proyectos y acceso.
- Persistencia de planificación y conversaciones.
- Gestión del contexto.
- Orquestación del agente.
- Validación y aplicación de modificaciones.
- Integración con Gemini.

**Base de datos**
- Proyectos y sus secciones.
- Mensajes.
- Decisiones.
- Resúmenes contextuales.
- Propuestas de modificación.

El backend será responsable de validar las operaciones y garantizar la integridad de los datos.

### 3.3. Base de datos y persistencia

PostgreSQL será el sistema principal de almacenamiento. SQLAlchemy gestionará el acceso a los datos y Alembic las migraciones.

El modelo de datos contempla seis entidades principales:

- `Project`: proyecto y credenciales de acceso.
- `ProjectSection`: las cinco secciones de planificación.
- `Message`: historial de conversación asociado a un proyecto y una sección.
- `ProjectDecision`: decisiones aprobadas y su estado.
- `ContextSummary`: resumen contextual compartido del proyecto.
- `ChangeProposal`: propuestas de modificación y su estado.

Los datos de cada proyecto deberán mantenerse aislados. Las relaciones y restricciones de la base de datos garantizarán la integridad entre proyectos, secciones y registros asociados.

La planificación estructurada será la fuente de verdad del proyecto. El historial y el resumen contextual complementarán esa información.

### 3.4. Infraestructura y desarrollo

- Git y GitHub para control de versiones.
- GitHub Actions para integración continua.
- Docker para el entorno local cuando resulte necesario.
- Neon para PostgreSQL en producción.
- Render para el despliegue de frontend y backend.

La persistencia no dependerá del sistema de archivos local del servidor.

### 3.5. Integraciones externas

La única integración externa de IA prevista para el MVP será Gemini API, mediante Pydantic AI desde el backend.

Quedan fuera del alcance inicial:
- Búsqueda web externa.
- Acceso a repositorios.
- Otros proveedores de IA en paralelo.
- Servicios externos de almacenamiento de archivos.

---

## 4. Definición del producto

### 4.1. Estructura de planificación

La planificación se organiza en cinco secciones:

1. **Project Definition:** definición del problema, objetivos y características generales.
2. **Feasibility:** evaluación de viabilidad, recursos, limitaciones y riesgos.
3. **Technical Design:** tecnologías, arquitectura y decisiones técnicas.
4. **Scope & MVP:** alcance funcional, prioridades y exclusiones.
5. **Roadmap:** fases, tareas, dependencias y planificación temporal.

Las secciones tendrán información estructurada propia y conversaciones independientes.

Cada sección se desarrollará progresivamente mediante la conversación con el agente. El usuario podrá comenzar con una idea inicial, aunque esté poco definida, y el agente le ayudará a concretarla mediante preguntas, análisis y recomendaciones.

No será necesario que el usuario conozca todos los campos de planificación ni que proporcione la información completa desde el principio. El agente deberá adaptar la conversación a la información disponible y al estado de desarrollo del proyecto.

La definición del proyecto servirá de base para desarrollar las secciones de viabilidad, diseño técnico y alcance. El roadmap se recomienda cuando las demás áreas estén suficientemente desarrolladas.

El registro de decisiones será transversal y conservará las decisiones aprobadas, su justificación y su evolución.

### 4.2. Experiencia de usuario

La aplicación tendrá dos áreas principales:

**Navegación y planificación**
- Sidebar con acceso a las cinco secciones.
- Identificación de la sección activa y su estado.
- Acceso a la información estructurada del proyecto.

**Área de trabajo**
- La conversación con el agente será el elemento central de la experiencia.
- El usuario podrá plantear preguntas, aportar información y revisar recomendaciones.
- La planificación y las propuestas se consultarán dentro del flujo de trabajo.

La interfaz utilizará una identidad visual inspirada en la cartografía y las expediciones científicas históricas, con una estética sobria y profesional.

### 4.3. Funcionalidades del MVP

- Crear y recuperar proyectos mediante una clave privada.
- Acceder sin registro ni cuentas tradicionales.
- Conversar con un agente técnico.
- Consultar y desarrollar las cinco secciones.
- Mantener conversaciones e información contextual entre sesiones.
- Registrar decisiones aprobadas.
- Proponer modificaciones y solicitar autorización.
- Eliminar proyectos y sus datos asociados.
- Desplegar la aplicación públicamente.
- Disponer de pruebas automatizadas para las funcionalidades principales.

La exportación PDF es deseable, pero no bloqueará la finalización del MVP. La exportación JSON queda como ampliación secundaria.

### 4.4. Exclusiones del MVP

- Registro, login y gestión de cuentas.
- Colaboración entre usuarios.
- Edición simultánea.
- Aplicaciones móviles nativas.
- Generación o ejecución automática de código.
- Acceso a repositorios locales o GitHub.
- Navegación autónoma y búsqueda externa.
- Arquitectura multiagente.
- Importación de proyectos.
- Notificaciones por correo.
- Monetización y suscripciones.
- Analíticas avanzadas.

Estas capacidades podrán reconsiderarse en futuras versiones.

---

### 5.1. Comportamiento e instrucciones generales

PROJECT PLANNER utilizará un único agente de IA que actuará como asesor técnico especializado en la definición, evaluación y planificación de proyectos de software.

El agente acompañará al usuario durante todo el proceso, ayudándole a transformar una idea inicial en un proyecto estructurado y suficientemente definido.

**Construcción progresiva mediante conversación**

- El usuario podrá comenzar con una idea inicial, aunque sea incompleta o poco precisa.
- El agente desarrollará cada sección mediante una conversación progresiva.
- Hará preguntas adaptadas a la información que el usuario vaya proporcionando.
- Priorizará las cuestiones relevantes en cada momento, evitando interrogatorios y preguntas innecesarias.
- No exigirá que el usuario conozca previamente todos los aspectos técnicos ni que complete manualmente la estructura de planificación.
- Ayudará a concretar objetivos, requisitos, restricciones y decisiones a medida que avance la conversación.
- No será necesario completar todos los campos de una sección para poder continuar trabajando en el proyecto.

**Asesoramiento y análisis**

- Actuará como un asesor crítico y constructivo, no como un asistente que simplemente valida las ideas del usuario.
- Detectará riesgos, contradicciones, carencias y decisiones poco justificadas.
- Comparará alternativas y explicará sus ventajas, inconvenientes y consecuencias.
- Justificará sus recomendaciones y distinguirá entre recomendaciones propias y decisiones tomadas por el usuario.
- Adaptará el nivel de detalle y tecnicismo a las necesidades del usuario.
- Evitará repetir preguntas cuya respuesta ya esté disponible.

**Tratamiento de la información**

- No inventará información para completar la planificación.
- Distinguirá entre información confirmada, información provisional, aspectos desconocidos y recomendaciones.
- Preguntará cuando necesite aclarar información relevante.
- Reconocerá sus limitaciones e incertidumbres.
- Utilizará la planificación estructurada como fuente de verdad del proyecto.
- Consultará el contexto disponible para mantener la continuidad entre conversaciones.
- Detectará contradicciones entre la información nueva y las decisiones o restricciones existentes.
- Advertirá cuando un cambio pueda afectar a otras secciones del proyecto.

**Control y autonomía**

- No tomará decisiones en nombre del usuario.
- No modificará directamente la planificación estructurada.
- Cuando identifique información que deba incorporarse o actualizarse, podrá preparar una propuesta de modificación.
- Toda modificación requerirá aceptación explícita del usuario mediante el mecanismo de propuestas.
- No interpretará respuestas ambiguas como autorización para aplicar cambios.

**Identidad y alcance**

- Mantendrá un tono profesional, cercano, claro y didáctico.
- Su función será asesorar y ayudar a planificar, no desarrollar autónomamente el software.
- No generará código de implementación.
- No accederá a repositorios ni archivos locales.
- No realizará búsquedas web ni utilizará fuentes externas durante las conversaciones.
- No ejecutará acciones fuera de las herramientas expresamente autorizadas por la aplicación.

Estas instrucciones generales definirán el comportamiento del agente durante todas las conversaciones y complementarán el contexto específico de cada proyecto y sección.

### 5.2. Herramientas

Se prevén inicialmente dos herramientas:

**`get_project_information`**

Permite consultar información estructurada del proyecto, incluyendo secciones, decisiones, requisitos y restricciones.

**`create_change_proposal`**

Permite preparar una propuesta estructurada de modificación sin aplicarla directamente.

No se permitirá al agente acceder autónomamente a Internet, repositorios, archivos locales ni ejecutar código.

### 5.3. Propuestas y autorización

El proceso de modificación será:

1. El agente identifica una posible mejora o cambio.
2. Explica qué propone modificar y por qué.
3. El usuario acepta o rechaza la propuesta.
4. Si existe una aceptación inequívoca vinculada a esa propuesta concreta, el backend valida y aplica el cambio.
5. Si se rechaza, la planificación permanece intacta.

Una respuesta ambigua o un consentimiento que no esté claramente relacionado con la propuesta no autorizarán modificaciones.

Las decisiones no serán inmutables: una decisión vigente podrá sustituirse mediante una nueva propuesta aprobada, conservando el registro histórico de la anterior.

### 5.4. Gestión del contexto

El contexto se organizará en tres capas:

**1. Historial completo**

Todos los mensajes se almacenan en PostgreSQL y pueden recuperarse cuando sea necesario.

**2. Planificación estructurada**

Contiene el estado actual del proyecto y las decisiones aprobadas. Es la fuente de verdad.

**3. Resumen contextual**

Recoge información relevante de conversaciones anteriores que todavía no está reflejada en la planificación estructurada.

En cada interacción, el backend combinará la información estructurada pertinente, el resumen contextual y una selección de mensajes recientes de la sección activa.

No se enviará todo el historial al modelo en cada petición. El resumen se actualizará cuando el volumen de conversación lo justifique.

La estrategia concreta de selección, actualización y recuperación del contexto se validará mediante pruebas con el agente real.

---

## 6. Acceso y ciclo de vida de proyectos

### 6.1. Acceso mediante clave privada

No existirá un sistema tradicional de cuentas.

Cada proyecto tendrá una clave privada única que permitirá recuperar su acceso desde cualquier dispositivo.

Al crear un proyecto:

1. El backend genera una clave aleatoria mediante un mecanismo criptográficamente seguro.
2. Se almacena un hash de la clave, nunca el valor original.
3. Se muestra la clave al usuario y se advierte de la importancia de conservarla.
4. La clave permite recuperar el proyecto posteriormente.

La pérdida de la clave implica la pérdida de acceso al proyecto. No se contempla un mecanismo de recuperación alternativo.

La clave podrá mantenerse temporalmente en el navegador para facilitar la continuidad de la sesión, pero el acceso no dependerá del navegador original.

### 6.2. Multiplicidad y persistencia

- No habrá un límite de proyectos por usuario.
- Cada proyecto tendrá su propia clave, planificación, conversaciones y contexto.
- Los proyectos no tendrán caducidad automática.
- Los datos permanecerán almacenados hasta que el usuario solicite su eliminación.

### 6.3. Eliminación

El usuario podrá eliminar un proyecto y sus datos asociados, incluyendo:

- Secciones de planificación.
- Conversaciones.
- Resúmenes contextuales.
- Decisiones.
- Propuestas.

La implementación tendrá en cuenta las implicaciones de copias de seguridad y registros técnicos, sin prometer la eliminación inmediata de copias históricas ni de datos ya procesados por proveedores externos.

---

## 7. Seguridad y privacidad

La seguridad se aplicará tanto al acceso como a la gestión de datos.

Medidas previstas:

- Generación criptográficamente segura de claves privadas.
- Almacenamiento de hashes, nunca de claves originales.
- Validación de entradas en el backend.
- Control de acceso a los datos de cada proyecto.
- Protección frente a intentos repetidos de acceso.
- Protección de credenciales y secretos.
- HTTPS en producción.
- Gestión segura de las claves API del proveedor de IA.
- Eliminación de los datos asociados al borrar un proyecto.

Los datos de proyectos diferentes deberán permanecer aislados.

La información enviada a Gemini estará sujeta a las condiciones y políticas del proveedor. No se prometerá eliminar de sus sistemas información que ya haya sido procesada externamente.

---

## 8. Exportación

### 8.1. PDF

La exportación PDF es una funcionalidad deseable para el MVP.

Generará un documento legible y organizado a partir de la planificación estructurada, incluyendo:

- Información general del proyecto.
- Definición y viabilidad.
- Diseño técnico.
- Alcance y MVP.
- Roadmap.
- Decisiones relevantes.

Su implementación no deberá bloquear la finalización del núcleo funcional.

### 8.2. JSON

La exportación JSON queda como ampliación secundaria, orientada a facilitar copias de seguridad e integraciones futuras.

La importación de proyectos no forma parte del MVP.

---

## 9. Criterios de aceptación del MVP

Consideraremos terminado el MVP cuando:

- El usuario pueda crear y recuperar proyectos mediante su clave privada.
- Pueda conversar con el agente y recibir asesoramiento coherente con su proyecto.
- El agente consulte la planificación existente y utilice el contexto relevante.
- Las cinco secciones puedan desarrollarse, consultarse y actualizarse.
- Las conversaciones y los datos persistan entre sesiones.
- Las decisiones aprobadas queden registradas y se conserve su historial.
- Las modificaciones requieran autorización explícita.
- El usuario pueda eliminar sus proyectos y los datos asociados.
- La aplicación esté desplegada y sea accesible.
- Las funcionalidades principales cuenten con pruebas automatizadas.

La exportación PDF se intentará incluir si el alcance y el tiempo lo permiten. JSON no es un requisito del MVP.

---

## 10. Estado actual y documentación del proyecto

A fecha de 09/12/2026:

**Implementado y verificado**

- Estructura inicial del frontend y backend.
- Conexión con PostgreSQL, SQLAlchemy y Alembic.
- Seis modelos de datos y sus relaciones.
- Restricciones e integridad de datos en PostgreSQL.
- Creación, recuperación, autenticación y eliminación de proyectos mediante clave privada.
- Protección frente a intentos repetidos de acceso.
- Landing y primera versión visual del workspace.
- Navegación entre las cinco secciones.
- Integración inicial del frontend con la API de proyectos.
- Capa de servicios para planificación y decisiones.
- Validación y actualización de información estructurada.
- Gestión de decisiones y conservación de su historial.
- Persistencia y recuperación de mensajes por proyecto y sección.
- Gestión del resumen contextual compartido.
- Construcción del contexto del agente combinando información estructurada, resumen contextual y mensajes recientes.
- Configuración centralizada mediante Pydantic Settings.
- Integración inicial de Gemini API mediante Pydantic AI.
- Inicialización del agente Planner y primera petición real completada.
- Suite del backend: 118 pruebas superadas.

**Pendiente de desarrollo**

- Definición e integración de las instrucciones generales del agente.
- Integración de las herramientas de consulta y propuestas.
- Implementación del flujo completo de conversación.
- Actualización inteligente del resumen contextual.
- Verificación de la continuidad completa entre sesiones.
- Propuestas y aplicación autorizada de cambios.
- Integración funcional completa del frontend con el agente.
- Pruebas de comportamiento e integración.
- Despliegue de la aplicación.

### Documentación complementaria

- `PROJECT_SPEC.md`: visión, alcance, arquitectura y decisiones fundamentales del producto.
- `ROADMAP.md`: fases, tareas, estimaciones y progreso de implementación.
- `PROJECT_LOG.md`: registro cronológico de las sesiones y los hitos alcanzados.

Esta especificación es la referencia principal para conocer qué es PROJECT PLANNER y qué decisiones definen su diseño.

Las decisiones importantes que modifiquen el comportamiento, alcance o arquitectura deberán reflejarse en una nueva versión del documento.

## 11. Criterios generales de desarrollo

- Mantener el presupuesto objetivo de 0 €.
- Priorizar el núcleo funcional sobre las características accesorias.
- Evitar complejidad innecesaria y soluciones para problemas hipotéticos.
- Mantener una separación clara entre frontend, backend y persistencia.
- Garantizar la integridad de los datos.
- Validar las modificaciones antes de aplicarlas.
- Controlar el consumo de tokens y las cuotas del proveedor de IA.
- Gestionar correctamente errores y límites externos.
- Proteger las claves y los datos de los proyectos.
- Mantener pruebas automatizadas de las funcionalidades importantes.

El objetivo no es construir una plataforma empresarial, sino una aplicación funcional, coherente, segura y técnicamente bien construida que demuestre conocimientos de desarrollo web, backend con Python e integración de agentes de IA.