# Gestión de Órdenes de Reparación (Proyecto Intermodular ASIR)

**Autor:** Juan Fernández Cascado (`juaanfdz11-commits`)  
**Centro:** IES Ciudad Jardín (Málaga)

Aplicación de escritorio desarrollada en **Python (CustomTkinter)** conectada de forma cifrada (SSL/TLS) a una base de datos **PostgreSQL** sobre **Debian 12** en entorno virtualizado **Proxmox VE** (`vmbr127`).

## Estructura del repositorio
- `app/`: Código fuente de la aplicación de escritorio (`main.py`, `database.py`, `models.py`, `ui/`).
- `db/`: Scripts SQL de creación del esquema (`schema.sql`) y datos ficticios (`seed_data.sql`).
- `infra/`: Scripts de copias de seguridad automatizadas (`pg_dump` + `cron`) y notas de configuración de red y seguridad (`vmbr127`, `UFW`, `pg_hba.conf`).
