# 3. Análisis de requisitos y actores

> **Estado del documento:** borrador de Sprint 0 redactado por la coordinación. Pendiente de
> revisión por el equipo (backend, Qt, sostenibilidad) y de la validación docente de las
> decisiones abiertas de la sección 3.8. Las prioridades son una propuesta.

## 3.1 Alcance

SIMACIRCULAR es un proyecto formativo, no una plataforma comercial completa. La prioridad es
integrar correctamente los módulos y completar un flujo funcional de principio a fin.

**Dentro del alcance (MVP)**

- Publicar, explorar, solicitar y reservar objetos con tres modalidades: donación, préstamo e
  intercambio.
- Aceptar o rechazar solicitudes y registrar la entrega.
- Historial, favoritos, perfil y retos de reutilización.
- Gestión de incidencias y moderación de contenido.
- Al menos tres indicadores de sostenibilidad visibles en la aplicación.

**Fuera del alcance** (solo se incorporarán si el núcleo está estable)

- Ventas comerciales reales, salvo acuerdo expreso.
- Mensajería, notificaciones avanzadas, gamificación compleja, recomendaciones y analítica avanzada.

## 3.2 Actores

| Actor | Descripción | Qué hace en la plataforma |
|---|---|---|
| **Alumnado** | Estudiantes del centro | Publica objetos, los explora, los solicita, consulta su historial y participa en los retos |
| **Profesorado** | Docentes del centro | Lo mismo que el alumnado; además puede impulsar retos de clase |
| **PAS** | Personal de administración y servicios | Publica material del centro y participa en las entregas |
| **Administración** | Personas con rol de moderación | Modera publicaciones, gestiona incidencias, cambia estados y consulta estadísticas e indicadores |
| **API Spring Boot** | Sistema | Aplica la lógica de negocio, la autenticación y la autorización por roles |
| **Odoo** | Sistema | Guarda y administra las entidades del dominio y sus reglas de integridad |

**Clientes:** la app móvil la usan alumnado, profesorado y PAS; la aplicación de escritorio Qt la
usa la administración.

**Roles técnicos propuestos:** *usuario* (alumnado, profesorado y PAS, distinguidos por un tipo de
persona) y *administrador/moderador*. La forma de representar a las personas en Odoo está pendiente
de validación (ver 3.8).

## 3.3 Flujo mínimo del producto

1. Una persona se registra o inicia sesión.
2. **Publica** un objeto con fotografía, título, descripción, categoría, estado y modalidad.
3. Otra persona lo **consulta** en el catálogo y lo **solicita**.
4. La propietaria o el propietario **acepta o rechaza** la solicitud.
5. Se **registra la entrega** y queda guardada la reutilización (transacción).
6. Los **indicadores de sostenibilidad** se actualizan con la reutilización registrada.

Si surge un problema o contenido inadecuado en cualquier punto, se abre una **incidencia** que
gestiona la administración.

## 3.4 Requisitos funcionales

Prioridad (adaptación en español de MoSCoW): **D** = debe (imprescindible para el MVP), **S** = debería, **C** = podría.

| ID | Requisito | Actores | Componente | Prio. | Origen |
|---|---|---|---|---|---|
| RF-01 | Registrarse e iniciar sesión con identidad y credenciales propias de la app | Todos | API, app | D | §10.1 |
| RF-02 | Consultar y editar el perfil de usuario | Alumnado, profesorado, PAS | App | D | §4, §9 |
| RF-03 | Publicar un objeto con fotografía, título, descripción, categoría, estado y modalidad | Alumnado, profesorado, PAS | App, API | D | §9 |
| RF-04 | Elegir la modalidad de la publicación: donación, préstamo o intercambio | Alumnado, profesorado, PAS | App, API | D | §9 |
| RF-05 | Editar o retirar las publicaciones propias | Alumnado, profesorado, PAS | App, API | S | Propuesta |
| RF-06 | Explorar los objetos disponibles con búsqueda y filtros | Alumnado, profesorado, PAS | App, API | D | §9 |
| RF-07 | Ver el detalle de un objeto | Alumnado, profesorado, PAS | App, API | D | §9 |
| RF-08 | Solicitar o reservar un objeto | Alumnado, profesorado, PAS | App, API | D | §9 |
| RF-09 | Aceptar o rechazar las solicitudes recibidas | Alumnado, profesorado, PAS | App, API | D | §9 |
| RF-10 | Registrar la entrega y guardar la transacción de reutilización | Alumnado, profesorado, PAS | App, API, Odoo | D | §9, §10 |
| RF-11 | Consultar el historial de publicaciones y reutilizaciones | Alumnado, profesorado, PAS | App, API | D | §9 |
| RF-12 | Marcar objetos como favoritos | Alumnado, profesorado, PAS | App | S | §8 |
| RF-13 | Participar en retos de reutilización y ver su progreso | Alumnado, profesorado, PAS | App, API | S | §8, §9 |
| RF-14 | Reportar contenido inadecuado o un problema, creando una incidencia | Alumnado, profesorado, PAS | App, API | D | §9 |
| RF-15 | Moderar publicaciones: buscar, filtrar y cambiar su estado | Administración | Qt, API | D | §8 |
| RF-16 | Gestionar las incidencias: revisar, resolver y cerrar | Administración | Qt, API | D | §8, §9 |
| RF-17 | Mostrar un panel con estadísticas e indicadores | Administración | Qt, API | D | §8 |
| RF-18 | Mostrar al menos tres indicadores de sostenibilidad en la aplicación | Todos | App, API | D | §8, §9 |
| RF-19 | Administrar con vistas CRUD todas las entidades del dominio | Administración | Odoo | D | §8, §10 |
| RF-20 | Integrar Spring Boot con Odoo para las operaciones sobre sus modelos | Sistema | API, Odoo | D | §10.1 |

## 3.5 Requisitos no funcionales

| ID | Requisito | Ámbito | Prio. | Origen |
|---|---|---|---|---|
| RNF-01 | Autenticación y autorización por roles; un usuario no puede invocar operaciones de moderación | API | D | §8 |
| RNF-02 | Las contraseñas se almacenan con un hash seguro (no reversible) y la sesión se gestiona con tokens | API, app | D | §5, §14 |
| RNF-03 | Las comunicaciones con la API en la nube van cifradas (HTTPS) | Nube | D | §5, §14 |
| RNF-04 | Minimización de datos personales y medidas de protección de datos | Todos | D | §5, §14 |
| RNF-05 | Diseño accesible y usable: contraste suficiente, tamaños legibles y descripciones de contenido | App, Qt | D | §5, §14 |
| RNF-06 | Los datos ambientales estimados se identifican como estimación y su criterio de cálculo está documentado | App, Qt, docs | D | §9 |
| RNF-07 | Las escrituras sobre modelos de Odoo respetan permisos, validaciones e integridad | API, Odoo | D | §10.1 |
| RNF-08 | Principios de Green IT: optimizar recursos en la nube, imágenes con tamaño ajustado y listas paginadas | Todos | S | §14 |
| RNF-09 | Tecnologías abiertas y decisiones técnicas justificadas por escrito | Todos | D | §14 |
| RNF-10 | Calidad del código y pruebas del flujo mínimo; uso profesional de Git con ramas y Pull Requests | Todos | D | §5, §11 |
| RNF-11 | Modelo de servicio replicable en otros centros educativos | Docs, nube | S | §8, §14 |
| RNF-12 | Los errores se muestran con mensajes claros y la app admite estados de carga y vacíos | App, Qt | S | Propuesta |

## 3.6 Trazabilidad

| Grupo de requisitos | Componente | Etiquetas de RA | Issue de seguimiento |
|---|---|---|---|
| RF-01 a RF-14 (uso desde el móvil) | App móvil | `RA-PMDM` | Se crearán en el sprint de enero |
| RF-15 a RF-17 (administración) | Qt | `RA-DI` | Se crearán en el sprint de enero |
| RF-01, RF-03 a RF-11, RF-14, RF-18 (lógica y API) | Spring Boot | `RA-PSP`, `RA-AD` | Contrato de API en Sprint 0 (#13) |
| RF-10, RF-19, RF-20 (modelos y CRUD) | Odoo | `RA-SGE`, `RA-AD` | Modelo de datos (#11) y entorno Odoo (#12) |
| RF-18, RNF-06 (indicadores) | Sostenibilidad | `RA-SOST` | Indicadores (#16) |
| RNF-03, RNF-08 (despliegue) | Nube | `RA-NUBE` | Arquitectura de despliegue (#17) |

## 3.7 Criterios de aceptación del flujo mínimo

El flujo mínimo se considera aceptado cuando, en la demo funcional de febrero y marzo:

- Una persona publica un objeto desde la app y aparece en el catálogo.
- Otra persona lo encuentra, lo solicita y recibe la respuesta.
- Al aceptarse y entregarse, la reutilización queda registrada y se reflejan los indicadores.
- La administración ve la actividad en la aplicación Qt y en Odoo.
- Ninguna de las operaciones salta las reglas de integridad ni los permisos por rol.

## 3.8 Decisiones pendientes de validación docente

Recogidas del apartado 10.2 del enunciado:

- ¿Las personas usuarias se representan como `res.partner` o en un modelo específico vinculado a contactos? (SGE)
- ¿Qué operaciones pasan por la API/ORM de Odoo y existe alguna tabla propia con acceso directo autorizado desde Spring Boot? (SGE, PSP, AD)
- ¿Qué pantallas administrativas van en Qt y cuáles quedan como CRUD de mantenimiento en Odoo? (DI, SGE)
- ¿Se confirma que las ventas comerciales quedan fuera del MVP? (Coordinación, SGE)
