# Arquitectura general

![Arquitectura general de SIMACIRCULAR: la app móvil y la aplicación Qt se conectan a la API de Spring Boot, que trabaja con Odoo y PostgreSQL en la nube](img/arquitectura-general.png)

## Componentes

| Componente | Tecnología | Qué hace | Quién lo usa |
|---|---|---|---|
| App móvil | Android y Kotlin | Catálogo, publicación, solicitudes, perfil, historial, favoritos y retos | Alumnado, profesorado y PAS |
| Aplicación de escritorio | Qt | Moderación, cambios de estado, incidencias y panel de indicadores | Administración |
| API REST | Spring Boot | Autenticación, roles y lógica de negocio | La app móvil y Qt |
| Gestión | Odoo | Modelos de las entidades, menús y vistas CRUD, reglas de integridad e informes | Administración |
| Base de datos | PostgreSQL | Motor de persistencia común | Odoo y, solo en tablas acordadas, la API |
| Nube | AWS | Alojamiento de la API, la base de datos y Odoo | |

## Cómo se comunican

- **La app móvil y Qt solo hablan con la API**, por HTTPS y con datos en JSON. Nunca acceden directamente a la base de datos ni a Odoo.
- **Spring Boot trabaja con Odoo a través de su API/ORM.** Es la vía por defecto, porque así se respetan los permisos, las validaciones y la integridad de los datos.
- **Spring Boot solo accede directamente a PostgreSQL en tablas acordadas y documentadas.** Compartir el mismo motor no permite escribir en las tablas internas de Odoo.
- **Odoo define las entidades del dominio** y las guarda en PostgreSQL.

## Decisiones pendientes de validación docente

El diagrama recoge la propuesta del equipo. Estos puntos se confirmarán con el profesorado:

| Decisión | Módulos | Issue |
|---|---|---|
| Representar a los usuarios como `res.partner` o con un modelo propio vinculado a contactos | SGE | [#18](https://github.com/simacircular/simacircular-platform/issues/18) |
| Qué tablas pueden tener acceso directo desde Spring Boot, si hay alguna | SGE, PSP y AD | [#19](https://github.com/simacircular/simacircular-platform/issues/19) |
| Qué funciones de administración van en Qt y cuáles en Odoo | DI y SGE | [#15](https://github.com/simacircular/simacircular-platform/issues/15) |
