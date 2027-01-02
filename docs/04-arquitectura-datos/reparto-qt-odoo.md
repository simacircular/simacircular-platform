# Reparto de funciones entre Qt y Odoo
Propuesta del equipo, pendiente de validar con el profesorado de DI y SGE.

**Idea general:** Qt se usa para el seguimiento y la moderación del día a día, y Odoo para el mantenimiento de los datos.

| Función | Qt | Odoo | Por qué |
|---|---|---|---|
| Moderar publicaciones | Sí | No | Es una tarea diaria que necesita búsqueda, filtros y acciones rápidas. |
| Gestionar incidencias | Sí | No | Se revisan y resuelven junto a la moderación. |
| Ver indicadores y gráficos | Sí | No | El dashboard corresponde a la aplicación de escritorio. |
| Dar de alta categorías | No | Sí | Es mantenimiento de datos (CRUD). |
| Gestionar usuarios | No | Sí | Odoo centraliza los datos, roles y permisos. |
| Crear retos | No | Sí | Es un alta de datos; Qt solo muestra su progreso. |
| Corregir un dato a mano | No | Sí | Las vistas de Odoo ya permiten editar los registros. |
