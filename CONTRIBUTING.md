# Guía de contribución

## Ramas

- `main`: versión estable y entregable. Solo recibe fusiones desde `develop` mediante Pull Request.
- `develop`: integración continua del trabajo del equipo.
- Ramas de trabajo, siempre desde `develop`: `feature/<componente>-<descripcion-corta>`, `fix/<componente>-<descripcion>`, `docs/<descripcion>`.
  Ejemplo: `feature/app-catalogo-filtros`.
- `main` y `develop` están protegidas: no se hace push directo ni force push.

## Commits

Formato [Conventional Commits](https://www.conventionalcommits.org/es/) en español:

```
tipo(ámbito): descripción en imperativo
```

Tipos: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `ci`.
Ámbitos: `spring`, `odoo`, `qt`, `app`, `cloud`, `docs`, `repo`.

## Issues

- Se crean con la plantilla **Tarea del proyecto** (descripción, RA/CE, tareas, criterios de aceptación, pruebas y evidencia final).
- Cada issue lleva **una etiqueta técnica** y **al menos una etiqueta de RA**.

### Etiquetas técnicas

`backend-spring` · `backend-odoo` · `frontend-qt` · `frontend-app` · `docs` · `tests` · `cloud` · `sostenibilitat` · `UX` · `bug`

### Etiquetas de trazabilidad competencial

`RA-AD` · `RA-DI` · `RA-PSP` · `RA-PMDM` · `RA-SGE` · `RA-NUBE` · `RA-SOST`

## Pull Requests

1. Abre la PR contra `develop` con la plantilla del repositorio.
2. Enlaza la issue (`Closes #n`) e indica las pruebas realizadas y la evidencia (captura, demo o documento).
3. Necesita la revisión de al menos una persona distinta de quien la abre. El profesorado revisa las PR importantes.
4. Se fusiona con *squash* o *merge* cuando la revisión está aprobada y no hay conflictos.

## Seguridad y datos

- Nunca se suben contraseñas, tokens, claves ni datos personales. Usa variables de entorno y un `.env` local (ignorado por Git).
- Se minimizan los datos personales y los indicadores ambientales estimados se identifican como tales.

## Documentación

Todo avance relevante se refleja en `docs/` y en el [diario de seguimiento](docs/diario-seguimiento.md).
