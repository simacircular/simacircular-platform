# 5. Implementación: Spring Boot, Odoo, Qt, app móvil y nube

## Despliegue en AWS

> Diseño propuesto para Sprint 0, todavía no desplegado. Prioriza un coste y un consumo bajos para un centro educativo.

```mermaid
flowchart TB
    app["App Android"]
    qt["Aplicación Qt"]
    nav["Navegador (administración)"]

    subgraph aws["AWS · región eu-south-2 (España)"]
        subgraph vpc["VPC 10.0.0.0/16"]
            igw["Internet Gateway"]
            subgraph publica["Subred pública (AZ a)"]
                subgraph ec2["EC2 t4g.medium · Docker Compose · IP elástica"]
                    proxy["Proxy inverso Caddy<br/>TLS :443"]
                    spring["API Spring Boot :8080"]
                    odoo["Odoo :8069"]
                end
            end
            subgraph privada["Subredes privadas (AZ a y AZ b)"]
                rds[("RDS PostgreSQL db.t4g.micro<br/>BD de Odoo")]
            end
        end
        s3[("S3 privado<br/>fotografías")]
        ssm["Systems Manager<br/>secretos y acceso de administración"]
        cw["CloudWatch<br/>logs y alarmas"]
        budget["AWS Budgets<br/>aviso de gasto"]
    end

    app -- "HTTPS" --> igw
    qt -- "HTTPS" --> igw
    nav -- "HTTPS" --> igw
    igw --> proxy
    proxy -- "api.dominio" --> spring
    proxy -- "odoo.dominio" --> odoo
    spring -- "API de Odoo" --> odoo
    spring -. "tablas propias (#19)" .-> rds
    odoo --> rds
    spring -- "rol IAM" --> s3
    app -- "URL prefirmada" --> s3
    ec2 --> ssm
    ec2 --> cw
```

La app sube y descarga las fotografías directamente en S3 con URL prefirmadas de corta duración que genera la API.

### Seguridad de red

| Recurso | Entrada permitida |
|---|---|
| Grupo de seguridad de EC2 | 443 y 80 (redirección y certificado) desde Internet. Sin puerto 22 |
| Grupo de seguridad de RDS | 5432 solo desde el grupo de seguridad de EC2 |
| Bucket S3 | Acceso público bloqueado |
| Odoo (`odoo.dominio`) | Restringido en el proxy a las IP del centro |

### Decisiones y límites

| Decisión | Motivo | Contrapartida |
|---|---|---|
| Una sola EC2 con contenedores | Menos recursos encendidos | Si cae la instancia, cae el servicio |
| Sin balanceador ni NAT Gateway | Evita costes fijos | No hay alta disponibilidad |
| RDS en subredes privadas, una sola AZ | Copias automáticas y base de datos aislada | Sin conmutación automática |
| Instancias Graviton (ARM) | Mejor rendimiento por vatio | Las imágenes Docker deben ser `arm64` |
| Systems Manager en lugar de SSH | No se expone ningún puerto de administración | Requiere un rol IAM en la instancia |

Los ficheros adjuntos de Odoo quedan en el disco de la EC2, así que necesitan snapshots de EBS además de las copias de RDS.

### Antes de desplegar

- Confirmar qué cuenta se usará. Los laboratorios de AWS Academy suelen limitar regiones, tipos de instancia y permisos IAM. En ese caso, usar `us-east-1`, `t3.medium` si no hay Graviton y el rol que proporcione el laboratorio.
- Disponer de un dominio para los certificados TLS.
- Estimar el coste mensual con AWS Pricing Calculator.
