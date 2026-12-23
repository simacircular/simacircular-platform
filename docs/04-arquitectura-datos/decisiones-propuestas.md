# Propuestas para validación docente

El apartado 10.2 del enunciado deja varias decisiones pendientes de validar con el profesorado. Este
documento recoge la propuesta del equipo para tres de ellas, con su justificación y las
alternativas valoradas. El reparto de funciones entre Qt y Odoo se trata aparte, en la issue
[#15](https://github.com/simacircular/simacircular-platform/issues/15).

| Decisión | Propuesta | Valida | Estado |
|---|---|---|---|
| [Usuarios finales](#1-usuarios-finales) (#18) | Modelo propio vinculado a `res.partner` | SGE | Pendiente |
| [Acceso a los datos](#2-acceso-a-los-datos) (#19) | Todo por la API de Odoo, salvo las credenciales y sesiones | SGE, PSP y AD | Pendiente |
| [Alcance comercial](#3-alcance-comercial) (#20) | Sin ventas en el MVP | Coordinación y SGE | Pendiente |

## 1. Usuarios finales

**Pregunta:** ¿las personas que usan SIMACIRCULAR se representan directamente como `res.partner` o en
un modelo específico vinculado a contactos?

**Propuesta:** un modelo propio de usuario en Odoo, vinculado a un contacto (`res.partner`).

- `res.partner` guarda los datos de contacto: nombre y correo.
- El modelo propio guarda lo específico de la plataforma: rol, tipo de persona (alumnado,
  profesorado o PAS), estado y actividad.
- No se crean cuentas internas de Odoo para estas personas.

**Por qué**

- Aprovecha los contactos de Odoo sin llenarlos de campos que solo sirven a SIMACIRCULAR.
- Separa a las personas usuarias de otros contactos que pueda haber en Odoo.
- Permite controlar el rol y dar de baja a una persona sin borrar su contacto.

| Alternativa | Por qué no se elige |
|---|---|
| Usar solo `res.partner`, ampliado con campos propios | Es más simple, pero mezcla los usuarios de la plataforma con el resto de contactos |
| Crear usuarios internos de Odoo (`res.users`) | El enunciado indica que no es necesario, y daría a estas personas una cuenta en Odoo que no necesitan |

## 2. Acceso a los datos

**Pregunta:** ¿qué operaciones pasan por la API de Odoo y qué tablas pueden tener acceso directo desde
Spring Boot?

**Propuesta:** todas las entidades del dominio se leen y se escriben a través de la API/ORM de Odoo. La
única excepción son dos tablas técnicas de la API, las credenciales y las sesiones.

| Datos | Vía | Responsable del dato |
|---|---|---|
| Usuario, categoría, publicación, solicitud, transacción, incidencia, reto e indicador | API/ORM de Odoo, para leer y escribir | Odoo |
| Credenciales (hash de la contraseña) y sesiones | Acceso directo a PostgreSQL | Spring Boot |
| Tablas internas de Odoo | Sin acceso directo, ni siquiera de lectura | Odoo |

**Condiciones de la excepción**

- Las dos tablas estarían en un esquema separado de las tablas de Odoo.
- Spring Boot se conectaría con un usuario de PostgreSQL que solo tenga permisos sobre ese esquema.
- Si al registrar a una persona falla uno de los dos pasos (crear el usuario en Odoo o guardar sus
  credenciales), se deshace el otro, para que no queden datos a medias.

**Por qué**

- Pasar por Odoo respeta sus permisos, validaciones y automatismos, como pide el apartado 10.1.
- Las credenciales las gestiona la aplicación, no Odoo. Así el hash de las contraseñas no queda a la
  vista en los menús ni en las vistas CRUD.
- Cada dato tiene un único responsable, lo que evita duplicados y problemas de sincronización.

| Alternativa | Por qué no se elige |
|---|---|
| Que Spring Boot escriba directamente en las tablas de Odoo | Elude las reglas de integridad, y el enunciado no lo acepta |
| Guardar también las credenciales en Odoo, sin ningún acceso directo | Es viable y más simple. Sería el plan B si no se autoriza la excepción |

## 3. Alcance comercial

**Pregunta:** ¿las ventas reales quedan fuera del MVP?

**Propuesta:** sí. SIMACIRCULAR solo gestiona donaciones, préstamos e intercambios.

- Los objetos no tienen precio, y no hay pagos, pedidos de venta ni facturas.
- Los objetos y las transacciones usan modelos propios, no `product.product` ni las ventas de Odoo.
- Ofrecer la plataforma como servicio a otros centros se trabajará solo como propuesta de
  emprendimiento en la memoria, sin desarrollarlo en la aplicación.

**Por qué**

- El objetivo del proyecto es la reutilización dentro del centro, no la venta.
- Manejar dinero añadiría obligaciones legales y de seguridad que no aportan al flujo mínimo.
- El tiempo se dedica a integrar bien los componentes, que es la prioridad que marca el enunciado.

## Si la respuesta es distinta

| Decisión | Qué habría que cambiar |
|---|---|
| Usuarios finales | El modelo de datos de la entidad Usuario |
| Acceso a los datos | El inicio de sesión de la API y la flecha de acceso directo del diagrama de arquitectura |
| Alcance comercial | El alcance, los requisitos y el modelo de datos |

La decisión final y su fecha se anotarán en este documento y en el diario de seguimiento.
