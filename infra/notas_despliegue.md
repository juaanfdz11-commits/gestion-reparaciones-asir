# Guía de Despliegue e Infraestructura (Proxmox VE - vmbr103)

## 1. Esquema de direccionamiento IP (Red aislada vmbr103)
- Subred: 192.168.103.0/24 (sin puerta de enlace externa en producción o NAT temporal solo para instalar paquetes).
- Servidor Debian 12 (PostgreSQL): 192.168.103.10
- Cliente Windows 11 (App Python): 192.168.103.20

## 2. Seguridad en Debian 12 (UFW y PostgreSQL)
- Firewall UFW:
  ufw default deny incoming
  ufw default allow outgoing
  ufw allow from 192.168.103.20 to any port 5432 proto tcp
  ufw enable

- postgresql.conf: listen_addresses = '192.168.103.10' y ssl = on.
- pg_hba.conf:
  hostssl taller_reparaciones admin_reparaciones 192.168.103.20/32 scram-sha-256
