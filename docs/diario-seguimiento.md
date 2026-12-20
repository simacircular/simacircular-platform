# Diario de seguimiento del equipo

Cada reunión se registra con: fecha y equipo, miembros presentes, tareas avanzadas (con referencia a issues), bloqueos o necesidades, acuerdos y próximos pasos, y revisión docente.

---

## Acta 1 · Sesión inicial de coordinación

- **Fecha:** 17/12/2026
- **Equipo:** SIMACIRCULAR
- **Miembros presentes:** Asier, Aaron, Cesar, Xavi
- **Tareas avanzadas:** reparto inicial de responsabilidades por componente.
- **Bloqueos o necesidades:** validación docente de las decisiones sobre Odoo, Spring Boot y Qt.
- **Acuerdos y próximos pasos:** preparar los entregables de Sprint 0.
- **Revisión docente:** pendiente.

---

## Acta 2 · Reunión de seguimiento de Sprint 0

- **Fecha:** 20/12/2026
- **Hora:** 12:43 (hora de redacción del acta; las revisiones y fusiones de las Pull Requests se
  hicieron entre las 12:35 y las 12:43)
- **Equipo:** SIMACIRCULAR
- **Miembros presentes:** Asier, Aaron, Cesar, Xavi (reunión en llamada)
- **Tareas avanzadas:**
    - Reunión de seguimiento del equipo completo, en llamada.
    - Asier presentó el trabajo realizado tras la reunión del acta 1 (tareas de coordinación y GitHub):
        - Creación de la organización de GitHub `simacircular` y del repositorio `simacircular-platform`,
          con las ramas `main` y `develop` protegidas, 17 etiquetas (técnicas y de RA), plantillas de
          issue y de Pull Request y normas de contribución.
        - Backlog en el GitHub Project con las 20 issues de Sprint 0 (#1 a #20), repartidas por
          componente y responsable.
        - Documentación en Pull Requests: ficha del reto, MkDocs, requisitos y actores, y prototipos de
          las cuatro pantallas de la app móvil (también montados en Figma).
    - Asier invitó al equipo a la organización: Aaron, Cesar y Xavi ya son miembros, con permisos de
      escritura en el repositorio.
    - Conversación sobre el proyecto y definición de lo que hay que tener listo antes de enero
      (entregables de Sprint 0).
    - Revisión y fusión en `develop` de tres Pull Requests, cada una revisada por una persona distinta
      de quien la abrió:
        - Ficha del reto (#24): aprobada y fusionada por Xavi.
        - Publicación de la documentación con MkDocs (#21): aprobada y fusionada por Aaron.
        - Requisitos y actores (#23): aprobada y fusionada por Cesar.
- **Bloqueos o necesidades:**
    - Los prototipos de la app (#22) no se fusionan todavía: dependen de contrastar los campos de las
      pantallas con la estructura de datos de Aaron (#11).
    - El contrato de API (#13) bloquea el avance de la app móvil y de Qt.
    - Decisiones pendientes de validación docente: representación de usuarios en Odoo (#18),
      acceso a datos desde Spring Boot (#19), alcance comercial (#20) y reparto entre Qt y
      Odoo (#15).
- **Acuerdos y próximos pasos:**
    - Los prototipos (#22) se fusionarán cuando Aaron presente la estructura de datos en la próxima
      reunión y se ajusten las pantallas a ella.
    - Tener listos antes de enero los entregables de Sprint 0 que pide el enunciado: definición del
      proyecto, arquitectura, contrato de API, modelo de datos, entorno Odoo, prototipos de la app y
      de Qt, GitHub Project, MkDocs y backlog.
    - Aaron avanza #11, #12 y #13; Cesar #14 y #15; Xavi #16 y #17, antes del 03/01/2027.
    - Publicar la documentación en GitHub Pages con una Pull Request de `develop` a `main`.
    - Acordar la rotación de roles, el calendario de sprints y las revisiones quincenales (#2).
- **Revisión docente:** pendiente.
