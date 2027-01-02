# Prototipos de la aplicación Qt
Aplicación de escritorio para la administración: moderar publicaciones,
gestionar incidencias y consultar los indicadores.

## Cómo se navega
![Diagrama de navegación](qt/navegacion.png)
Tras iniciar sesión se abre el Panel, y desde el menú lateral se pasa a Publicaciones o Incidencias. El Detalle se abre desde una publicación y el botón «Volver» regresa a la lista. «Cerrar sesión» devuelve a la pantalla de inicio de sesión.

## Publicaciones
![Pantalla de publicaciones](qt/publicaciones.png)
Muestra las publicaciones con su título, categoría, propietario, modalidad y estado. Se puede buscar por título, filtrar por categoría, modalidad y estado, y abrir una publicación con doble clic.

## Detalle de una publicación
![Pantalla de detalle](qt/detalle.png)
Permite revisar la foto y los datos de un objeto. El administrador puede cambiar su estado (Borrador, Disponible, Reservada, Finalizada o Retirada) o retirarlo directamente.

## Incidencias
![Pantalla de incidencias](qt/incidencias.png)
La lista indica el asunto, quién informa y el estado de cada incidencia. Al seleccionar una se puede pasar a «En revisión», escribir la resolución y marcarla como «Resuelta».

## Panel de indicadores
![Panel de indicadores](qt/panel.png)
Muestra los objetos reutilizados, el residuo evitado en kg (estimación) y la circularidad en %, además de un gráfico mensual y el progreso de un reto. Sirve para seguir el impacto del proyecto en el centro.
