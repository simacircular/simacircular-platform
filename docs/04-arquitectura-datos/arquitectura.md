# Arquitectura (#5)

```mermaid
flowchart LR
    APP["App móvil<br/>Android"] -->|HTTPS / JSON + JWT| API
    QT["Escritorio Qt<br/>administración"] -->|HTTPS / JSON + JWT| API
    subgraph Nube
        API["API REST<br/>Spring Boot"] -->|"JSON-2 + API key"| ODOO["Odoo 19<br/>módulo simacircular"]
        ODOO -->|ORM| DB[("PostgreSQL")]
    end
    ADMIN["Administrador<br/>navegador"] -->|HTTPS| ODOO
```

| Componente | Responsabilidad |
|---|---|
| App y Qt | Interfaz; solo hablan con Spring Boot |
| Spring Boot | Autenticación, autorización por rol y contrato REST |
| Odoo | Propietario de los datos, reglas de integridad y CRUD |
| PostgreSQL | Persistencia; solo accede Odoo |
