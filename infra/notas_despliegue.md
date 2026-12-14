# Guía de Despliegue e Infraestructura (Proxmox VE - vmbr127)

## 1. Esquema de direccionamiento IP (Red aislada vmbr127)
- Subred: 192.168.127.0/24 (sin puerta de enlace externa en producción o NAT temporal solo para instalar paquetes).
- Servidor Debian 12 (PostgreSQL): 192.168.127.10
- Cliente Windows 11 (App Python): 192.168.127.20

## 2. Seguridad en Debian 12 (UFW y PostgreSQL)
- Firewall UFW:
  ufw default deny incoming
  ufw default allow outgoing
  ufw allow from 192.168.127.20 to any port 5432 proto tcp
  ufw enable

- postgresql.conf: listen_addresses = '192.168.127.10' y ssl = on.
- pg_hba.conf:
  hostssl reparaciones_db app_reparaciones 192.168.127.20/32 scram-sha-256
