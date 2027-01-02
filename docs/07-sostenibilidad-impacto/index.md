# 7. Sostenibilidad e impacto

## Indicadores

| Código | Indicador | Unidad | Tipo |
|---|---|---|---|
| IND-01 | Entregas de reutilización | entregas | Medido |
| IND-02 | Residuo potencialmente evitado | kg | Estimado |
| IND-03 | Emisiones potencialmente evitadas | kg CO₂e | Estimado |
| IND-04 | Tasa de aprovechamiento | % | Medido |

## Reglas comunes

- **Periodo:** curso académico, con filtro opcional por mes.
- **Reutilización completada:** transacción con entrega confirmada. Una solicitud o reserva no cuenta, y una transacción anulada se descuenta.
- **Objeto único:** en IND-02 e IND-03 cada objeto físico cuenta como máximo una vez por curso, aunque se preste varias veces.
- **Transparencia:** los valores estimados se muestran siempre con la etiqueta «estimado».

## IND-01 · Entregas de reutilización

```
IND-01 = número de objetos entregados en transacciones completadas del periodo
```

Incluye donaciones, préstamos e intercambios. Un intercambio de dos objetos suma 2. La devolución de un préstamo no suma.

## IND-02 · Residuo potencialmente evitado

```
IND-02 = Σ peso_kg(objeto)
```

Se suman los objetos únicos **donados o intercambiados**. Los préstamos se excluyen porque el objeto sigue con su propietario.

`peso_kg` es el peso declarado al publicar. Si falta, se usa el peso de referencia de su categoría, que el equipo debe fijar pesando una muestra de objetos.

## IND-03 · Emisiones potencialmente evitadas

```
IND-03 = Σ FE(categoría) × s
```

- Se suman los objetos únicos reutilizados (donación, préstamo o intercambio).
- `FE` es la huella de fabricación de un producto nuevo equivalente, en kg CO₂e.
- `s` es la tasa de sustitución: la proporción de reutilizaciones que evita realmente una compra nueva. Se propone `s = 0,5`. **Es un supuesto del equipo**, configurable, que conviene contrastar con una encuesta a los receptores.
- No se descuenta el transporte, porque se supone que la entrega se hace en el centro.

### Factores iniciales

| Categoría | FE (kg CO₂e) |
|---|---|
| Ordenador portátil | 154 |
| Tableta | 62 |
| Smartphone | 56 |
| Videoproyector | 44 |

Fuente: [Impact CO2 (ADEME)](https://impactco2.fr/outils/numerique), consultada el 01/01/2027. Cada valor es la huella total publicada multiplicada por su porcentaje de construcción, redondeada. Son referencias francesas.

Las categorías sin factor documentado (libros, calculadoras, cables, mobiliario, etc.) **no suman en IND-03**. Junto al resultado se publica la cobertura:

```
cobertura = objetos únicos con factor / objetos únicos reutilizados × 100
```

## IND-04 · Tasa de aprovechamiento

```
IND-04 = publicaciones del periodo con alguna reutilización completada
         / publicaciones del periodo × 100
```

Se excluyen las publicaciones retiradas por moderación o duplicadas. Se calcula a fecha de corte, así que las publicaciones recientes pueden reducir temporalmente el valor. Sin publicaciones se muestra «sin datos».

## Ejemplo de cálculo

Datos ficticios: 10 publicaciones, de las que acaban en reutilización un portátil donado (2 kg), una calculadora donada (0,1 kg), una tableta prestada 3 veces y dos libros intercambiados (0,5 kg cada uno).

| Indicador | Cálculo | Resultado |
|---|---|---|
| IND-01 | 1 + 1 + 3 + 2 | 7 entregas |
| IND-02 | 2 + 0,1 + 0,5 + 0,5 | 3,1 kg (estimado) |
| IND-03 | (154 + 62) × 0,5 | 108 kg CO₂e (estimado), cobertura 40 % |
| IND-04 | 5 / 10 × 100 | 50 % |

## Datos que debe registrar la plataforma

| Entidad | Campos necesarios |
|---|---|
| Publicación/Objeto | identificador, categoría, peso declarado (opcional), fecha de publicación, estado |
| Transacción | tipo, objetos, estado, fecha de entrega |
| Categoría | peso de referencia, factor, fuente, fecha y versión del factor |
| Configuración | tasa de sustitución `s` |

Cada informe debe guardar la versión de los factores y el valor de `s` utilizados, para poder comparar cursos.