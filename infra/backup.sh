#!/bin/bash
# ============================================================================
# Script de copia de seguridad automatizada para PostgreSQL (Proyecto ASIR)
# Autor: Juan Fernández Cascado
# Ubicación recomendada en Debian 12: /usr/local/bin/backup_reparaciones.sh
# Cron diario (02:00 AM): 0 2 * * * /usr/local/bin/backup_reparaciones.sh
# ============================================================================

BACKUP_DIR="/var/backups/postgresql"
DB_NAME="reparaciones_db"
DB_USER="postgres"
FECHA=$(date +"%Y%m%d_%H%M%S")
ARCHIVO="$BACKUP_DIR/${DB_NAME}_${FECHA}.sql.gz"
DIAS_RETENCION=14

mkdir -p "$BACKUP_DIR"

# Volcado comprimido de la base de datos
pg_dump -U "$DB_USER" "$DB_NAME" \vert{} gzip > "$ARCHIVO"

if [ $? -eq 0 ]; then
    echo "[$(date)] Backup completado correctamente:$ARCHIVO" >> /var/log/backup_reparaciones.log
    # Eliminar copias con más de 14 días de antigüedad
    find "$BACKUP_DIR" -type f -name "*.sql.gz" -mtime +$DIAS_RETENCION -delete
else
    echo "[$(date)] ERROR al realizar el backup de$DB_NAME" >> /var/log/backup_reparaciones.log
    exit 1
fi
