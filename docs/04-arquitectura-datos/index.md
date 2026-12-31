# 4. Diseño de la arquitectura y modelo de datos

## Estructura de datos de las 8 entidades (#11)

```mermaid
erDiagram
    USUARIO ||--o{ PUBLICACION : publica
    CATEGORIA ||--o{ PUBLICACION : clasifica
    PUBLICACION ||--o{ SOLICITUD : recibe
    USUARIO ||--o{ SOLICITUD : hace
    SOLICITUD ||--o| TRANSACCION : genera
    USUARIO ||--o{ INCIDENCIA : informa
    PUBLICACION |o--o{ INCIDENCIA : afecta
    TRANSACCION |o--o{ INCIDENCIA : afecta
    CATEGORIA |o--o{ RETO : limita
    USUARIO }o--o{ RETO : participa
```

`INDICADOR` no tiene relaciones: es una foto agregada por día.

| Entidad (modelo) | Campos principales (* obligatorio) | Estados | Reglas |
|---|---|---|---|
| Usuario `sima.usuario` | partner_id*, name*, email*, rol*, password_hash | activo / inactivo | Correo único |
| Categoría `sima.categoria` | name*, peso_orientativo, es_tic | activa / inactiva | Nombre único, peso ≥ 0 |
| Publicación `sima.publicacion` | name*, descripcion, imagen, categoria_id*, propietario_id*, modalidad*, conservacion* | borrador, disponible, reservada, finalizada, retirada | Solo se solicita si está disponible |
| Solicitud `sima.solicitud` | publicacion_id*, solicitante_id*, mensaje | pendiente, aceptada, rechazada, cancelada | No sobre lo propio; una activa por persona y objeto |
| Transacción `sima.transaccion` | solicitud_id*, publicacion_id, modalidad, fecha_entrega, fecha_prevista_devolucion | pendiente, entregada, devuelta, cancelada | Una por solicitud; se crea al aceptar |
| Incidencia `sima.incidencia` | name*, descripcion, informador_id*, publicacion_id, transaccion_id, resolucion | abierta, revision, resuelta | Publicación o transacción obligatoria |
| Reto `sima.reto` | name*, fecha_inicio*, fecha_fin*, objetivo*, categoria_id, participante_ids | según fechas | Progreso calculado (reutilizaciones de toda la comunidad) |
| Indicador `sima.indicador` | codigo*, fecha*, valor*, unidad*, es_estimacion, criterio | — | Uno por código y día |

## Flujo

1. Publicación `disponible`.
2. Solicitud `pendiente`.
3. Aceptar: solicitud `aceptada`, publicación `reservada`, transacción `pendiente`, resto de solicitudes `rechazada`.
4. Entregar: transacción `entregada`; publicación `finalizada` (en préstamo sigue `reservada` hasta devolver).
