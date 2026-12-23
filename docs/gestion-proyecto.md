# Roles y calendario

![Calendario de sprints y rotación de roles: cada persona mantiene su tecnología y rota la tarea de seguimiento](img/roles-y-calendario.png)

**Cada persona mantiene su tecnología durante todo el proyecto.** Lo que rota en cada sprint es una
tarea de seguimiento, de modo que las cuatro personas pasan una vez por cada rol.

> Las fechas de 2027 son orientativas. Se ajustarán con el profesorado cuando se confirmen la vuelta
> a clase, la semana de proyecto y la semana de exposiciones.

## Roles

| Rol | De qué se encarga en el sprint |
|---|---|
| **Coordinación** | Convoca las reuniones, mantiene el tablero al día y redacta el acta |
| **Seguimiento de backend** | Sigue el avance de Spring Boot, Odoo y PostgreSQL, y revisa sus Pull Requests |
| **Seguimiento de frontend** | Sigue el avance de la app móvil y de Qt, y revisa sus Pull Requests |
| **Documentación y calidad** | Comprueba que `docs/` está actualizado, que hay pruebas y que cada tarea tiene su evidencia |

Nadie revisa sus propias Pull Requests. Si coincide, las revisa la persona que coordina ese sprint, o
cualquier otra si también son suyas.

| Sprint | Coordinación | Seguimiento de backend | Seguimiento de frontend | Documentación y calidad |
|---|---|---|---|---|
| Sprint 0 | Asier | Aaron | Cesar | Xavi |
| Sprint 1 | Xavi | Cesar | Aaron | Asier |
| Sprint 2 | Cesar | Xavi | Asier | Aaron |
| Sprint 3 | Aaron | Asier | Xavi | Cesar |

## Sprints

| Sprint | Fechas orientativas | Al terminar se demuestra |
|---|---|---|
| **0 · Preparar** | Hasta el 03/01/2027 | Requisitos, arquitectura, prototipos y documentación publicada |
| **1 · Publicar** | 11/01 al 31/01/2027 | Una persona inicia sesión y publica un objeto, y otra lo ve en el catálogo |
| **2 · Reutilizar** | 01/02 al 28/02/2027 | Se solicita el objeto, se acepta y queda registrada la reutilización |
| **3 · Entregar** | 01/03 al 21/03/2027 | La demo completa, probada, y el ensayo de la defensa |

### Trabajo por componente

| Componente | Sprint 1 | Sprint 2 | Sprint 3 |
|---|---|---|---|
| **App móvil** (Asier) | Inicio de sesión, catálogo con filtros y publicación con fotografías | Solicitudes, historial, favoritos, retos e indicadores | Pruebas con usuarios y corrección de errores |
| **Spring Boot y Odoo** (Aaron) | Autenticación, roles y publicaciones; modelos y vistas CRUD | Solicitudes, transacciones, incidencias e indicadores | Pruebas de integración y corrección de errores |
| **Qt** (Cesar) | Conexión con la API, búsqueda y filtros | Moderación, incidencias y panel de indicadores | Pruebas y corrección de errores |
| **Nube y sostenibilidad** (Xavi) | Preparar el entorno en la nube | Primer despliegue de la API y la base de datos | Despliegue final, costes y propuesta de emprendimiento |

La memoria se redacta durante los tres sprints, no solo al final.

## Revisiones quincenales con el profesorado

| Semana orientativa | Qué se revisa |
|---|---|
| 18/01/2027 | Avance del Sprint 1 |
| 01/02/2027 | Cierre del Sprint 1 y plan del Sprint 2 |
| 15/02/2027 | Avance del Sprint 2 |
| 01/03/2027 | Demo del flujo mínimo y plan del Sprint 3 |
| 15/03/2027 | Ensayo de la defensa |

Cada revisión se recoge en el [diario de seguimiento](diario-seguimiento.md).

## Cómo se trabaja en cada sprint

1. **Inicio:** se eligen las issues del sprint y se reparten.
2. **Durante el sprint:** cada tarea va en su rama y su Pull Request, revisada por otra persona.
3. **Cierre:** demostración, acta y paso de los roles a la siguiente persona.
