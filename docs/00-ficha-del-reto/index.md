# Ficha del reto

| | |
|---|---|
| **Centro** | IES Lluís Simarro |
| **Ciclo** | Desarrollo de Aplicaciones Multiplataforma (grado superior), 2.º curso |
| **Curso** | 2026-2027 |
| **Modalidad** | Proyecto colaborativo por retos con repositorio GitHub |
| **Equipo** | Asier, Aaron, Cesar y Xavi |

## Título

**SIMACIRCULAR · «Dona-li una segona vida»**

Plataforma digital de economía circular y reutilización para la comunidad educativa.

## Contexto y necesidad detectada

Los centros educativos generan y consumen una gran cantidad de materiales: libros, material escolar,
componentes informáticos, dispositivos, cables, calculadoras, material deportivo, herramientas y
mobiliario. En muchos casos, estos objetos todavía tienen vida útil y pueden seguir utilizándose.

SIMACIRCULAR nace para facilitar la **donación, el préstamo, el intercambio y la reutilización** de
esos objetos dentro de la comunidad educativa.

## Problemas que se quieren resolver

- No existe un canal digital seguro para dar una segunda vida a los objetos del centro.
- Se pierden materiales reutilizables por falta de visibilidad y de coordinación entre personas.
- No se mide el impacto de las acciones de reutilización, por lo que no se puede comunicar ni mejorar.
- Las personas del centro no tienen una experiencia digital común que conecte alumnado, profesorado
  y personal.

## Objetivos del proyecto

**Objetivo general.** Diseñar e implementar una plataforma multiplataforma que permita publicar,
localizar, solicitar, reservar y registrar la reutilización de objetos dentro de la comunidad
educativa, con funciones de gestión, administración, sostenibilidad y análisis.

**Objetivos específicos**

1. Crear un canal digital seguro para dar una segunda vida a los objetos.
2. Fomentar hábitos de consumo responsable, reutilización y prevención de residuos.
3. Conectar alumnado, profesorado y personal del centro mediante una experiencia digital útil.
4. Medir el impacto con indicadores sencillos y comprensibles.
5. Aplicar los conocimientos técnicos de DAM a un producto coherente, realista y socialmente relevante.

**Objetivos de aprendizaje:** desarrollar una aplicación multiplataforma completa, diseñar una
arquitectura cliente-servidor con distintas tecnologías, aplicar metodologías ágiles y un uso
profesional de GitHub, integrar los módulos del ciclo en un único producto, aplicar principios de
seguridad, calidad, accesibilidad y protección de datos, incorporar criterios de sostenibilidad y
mejorar el trabajo colaborativo, la comunicación y la documentación.

## Módulos implicados y vinculación con RA/CE

| Módulo | Etiqueta | Aplicación directa al proyecto |
|---|---|---|
| Acceso a Datos (AD) | `RA-AD` | Modelo relacional de usuarios, objetos, categorías, solicitudes, transacciones e indicadores en PostgreSQL |
| Desarrollo de Interfaces (DI) | `RA-DI` | Aplicación de escritorio Qt para administración, moderación, gestión y visualización de datos |
| Programación de Servicios y Procesos (PSP) | `RA-PSP` | API REST, autenticación, autorización, servicios, concurrencia e integración con Odoo |
| Programación Multimedia y Dispositivos Móviles (PMDM) | `RA-PMDM` | App móvil para publicar objetos, consultar el catálogo, solicitarlos y ver el perfil |
| Sistemas de Gestión Empresarial (SGE) | `RA-SGE` | Modelos de todas las entidades en Odoo, vistas y menús CRUD, e integración con Spring Boot |
| Introducción al núvol públic | `RA-NUBE` | Despliegue, escalabilidad, seguridad básica y estimación de costes |
| Sostenibilitat | `RA-SOST` | Economía circular, prevención de residuos, indicadores de impacto y decisiones de Green IT |

Los resultados de aprendizaje y criterios de evaluación (RA/CE) concretos de cada módulo los
define el profesorado correspondiente. Cada issue del proyecto lleva la etiqueta del módulo, de modo
que la trazabilidad entre RA, issues, Pull Requests y funcionalidades queda registrada en GitHub.

## Actores

| Actor | Papel |
|---|---|
| Alumnado | Publica, consulta y solicita objetos; participa en los retos |
| Profesorado | Igual que el alumnado; puede impulsar retos de clase |
| PAS (personal de administración y servicios) | Publica material del centro y participa en las entregas |
| Administración | Modera contenido, gestiona incidencias y consulta indicadores |

Más detalle en [Requisitos y actores](../03-requisitos-actores/index.md).

## Criterios de sostenibilidad y digitalización

- Prevención de residuos y prolongación de la vida útil de los objetos.
- Prioridad a la reutilización frente a la sustitución o eliminación.
- Uso de tecnologías abiertas y decisiones técnicas justificadas.
- Optimización de recursos en el despliegue en la nube y principios de Green IT.
- Minimización de datos personales y medidas de seguridad.
- Diseño accesible y usable.
- Modelo de servicio replicable en otros centros educativos.
- Difusión de los resultados y del impacto de forma comprensible y responsable.

Los indicadores ambientales se usan con criterios prudentes: cuando un dato es una estimación (por
ejemplo, el peso de residuos evitados), se identifica como tal y se documenta su criterio de cálculo.

## Productos finales esperados

La solución se llama **SIMACIRCULAR Platform** y está formada por:

| Componente | Tecnología | Responsable |
|---|---|---|
| Backend de servicios | Spring Boot y PostgreSQL | Aaron |
| Backend de datos y gestión | Odoo | Aaron |
| Frontend de escritorio | Qt | Cesar |
| Frontend móvil | Kotlin (Android); Jetpack Compose y Material 3 propuestos | Asier |
| Despliegue, sostenibilidad y emprendimiento | AWS | Xavi |

Entregables: repositorio GitHub completo, documentación en `docs/`, API funcional con base de datos,
aplicación móvil, aplicación Qt de administración, módulo Odoo, despliegue en la nube, memoria
técnica y de sostenibilidad, y presentación con demostración final.

## Planificación

- **Sprint 0 (noviembre y diciembre):** definición del producto y preparación de la construcción:
  requisitos, arquitectura, modelo de datos, prototipos, GitHub Project, MkDocs y backlog.
- **Desarrollo (enero y febrero):** construcción del MVP por componentes.
- **Integración y cierre (marzo):** pruebas conjuntas en la semana de proyecto y defensa final.

**Flujo mínimo que debe funcionar en la demo:** una persona publica un objeto, otra lo consulta y lo
solicita, se acepta y queda registrada la reutilización.
