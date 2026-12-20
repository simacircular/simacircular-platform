# 5. Implementación: Spring Boot, Odoo, Qt, app móvil y nube

## 5.1 Aplicación móvil

### Prototipos de Sprint 0

Prototipos de las cuatro pantallas que exige el enunciado para la fase inicial: **catálogo, detalle, publicación y solicitud**. Cubren el flujo mínimo del producto: un usuario publica un objeto, otro lo consulta y lo solicita, y queda registrada la reutilización.

![Vista general de los cuatro prototipos](prototipos/vista-general.png)

Los prototipos se han montado también en Figma, con un marco por pantalla:

![Prototipos montados en Figma](prototipos/figma-lienzo.png)

#### Decisiones de diseño

- **Estilo:** negro y verde, plano y limpio, con poco texto. El verde se reserva para lo importante: acciones principales, elemento activo e indicadores.
- **Tecnología prevista:** Kotlin con Jetpack Compose y Material 3. Todos los colores, radios, espaciados y tamaños de texto saldrán de un único fichero de tema, para poder cambiar el estilo de toda la app en un solo sitio.
- **Identidad:** el logo y el nombre de la cabecera son provisionales y se cerrarán en la issue de identidad visual.
- **Sostenibilidad:** los datos de impacto ambiental se muestran siempre como *estimación*, según el criterio de prudencia del enunciado. Los valores de las pantallas son de ejemplo.

#### Pantallas

| Pantalla | Qué resuelve |
|---|---|
| **Catálogo** | Explorar los objetos disponibles con búsqueda, filtros por categoría, etiqueta de modalidad (donación, préstamo o intercambio) y favoritos. Incluye un resumen del impacto de la semana. |
| **Detalle** | Ver la fotografía, el estado, la duración y el propietario del objeto, y cuánto aporta al reto colectivo. Desde aquí se solicita el objeto. |
| **Publicación** | Publicar un objeto con fotografías, título, descripción, categoría, modalidad y estado. |
| **Solicitud** | Pedir un objeto con un mensaje, la fecha de devolución prevista y el lugar de entrega. |

<table>
<tr>
<td><img src="prototipos/catalogo.png" alt="Prototipo del catálogo" width="220"></td>
<td><img src="prototipos/detalle.png" alt="Prototipo del detalle de un objeto" width="220"></td>
<td><img src="prototipos/publicacion.png" alt="Prototipo de la publicación de un objeto" width="220"></td>
<td><img src="prototipos/solicitud.png" alt="Prototipo de la solicitud de un objeto" width="220"></td>
</tr>
<tr>
<td align="center">Catálogo</td>
<td align="center">Detalle</td>
<td align="center">Publicación</td>
<td align="center">Solicitud</td>
</tr>
</table>

## 5.2 Spring Boot

_Pendiente de redactar._

## 5.3 Odoo

_Pendiente de redactar._

## 5.4 Qt

_Pendiente de redactar._

## 5.5 Nube

_Pendiente de redactar._
