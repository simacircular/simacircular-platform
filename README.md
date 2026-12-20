# SIMACIRCULAR · «Dona-li una segona vida»

Plataforma digital de economía circular y reutilización para la comunidad educativa del **IES Lluís Simarro**.
Proyecto Intermodular de 2.º DAM · Curso 2026-2027.

SIMACIRCULAR permite **publicar, localizar, solicitar, reservar y registrar** la reutilización de objetos (donación, préstamo e intercambio) entre alumnado, profesorado y personal del centro, midiendo el impacto con indicadores de sostenibilidad.

## Componentes

| Carpeta | Tecnología | Responsabilidad |
|---|---|---|
| [`backend-spring/`](backend-spring/) | Spring Boot + PostgreSQL | API REST, autenticación por roles, lógica de negocio e indicadores |
| [`backend-odoo/`](backend-odoo/) | Odoo | Modelos de todas las entidades, vistas y menús CRUD, informes |
| [`frontend-qt/`](frontend-qt/) | Qt | Aplicación de escritorio: moderación, gestión y dashboard |
| [`frontend-app/`](frontend-app/) | Kotlin · Jetpack Compose · Material 3 | App móvil: catálogo, publicación, solicitudes, perfil y retos |
| [`cloud-aws/`](cloud-aws/) | AWS | Despliegue de API y base de datos, seguridad y costes |
| [`docs/`](docs/) | MkDocs | Documentación técnica, diario de seguimiento y memoria |

## Arquitectura

App móvil + Qt → API Spring Boot → PostgreSQL ↔ Odoo

## Flujo mínimo del producto

Un usuario publica un objeto → otro lo consulta y lo solicita → se acepta → queda registrada la reutilización y su indicador.

## Documentación

La documentación vive en [`docs/`](docs/index.md) y se publica con MkDocs en <https://simacircular.github.io/simacircular-platform/>. Para verla en local:

```bash
pip install -r requirements-docs.txt
mkdocs serve
```

## Cómo contribuir

Consulta [`CONTRIBUTING.md`](CONTRIBUTING.md): ramas por funcionalidad, commits convencionales, issues con etiquetas técnicas y de RA, y Pull Requests revisadas por el profesorado.

## Equipo

| Miembro | Rol y tecnologías |
|---|---|
| Asier | Kotlin (Android) · GitHub · Coordinación |
| Aaron | Odoo · Spring Boot · PostgreSQL |
| Cesar | Qt (escritorio) |
| Xavi | AWS · Sostenibilidad · Emprendimiento |
