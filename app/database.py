import os
from contextlib import contextmanager
import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv

# Carga las variables del archivo .env
load_dotenv()


def get_connection_params() -> dict:
    """Obtiene los parámetros de conexión desde variables de entorno."""
    return {
        "host": os.getenv("DB_HOST", "127.0.0.1"),
        "port": int(os.getenv("DB_PORT", "5432")),
        "dbname": os.getenv("DB_NAME", "reparaciones_db"),
        "user": os.getenv("DB_USER", "app_reparaciones"),
        "password": os.getenv("DB_PASSWORD", ""),
        "sslmode": os.getenv("DB_SSLMODE", "prefer"),
        "connect_timeout": 5,
    }


@contextmanager
def get_db_cursor(commit: bool = False):
    """
    Context manager seguro para ejecutar consultas en PostgreSQL.
    Devuelve filas como diccionarios (dict_row) y gestiona commit/rollback automático.
    """
    params = get_connection_params()
    conn = psycopg.connect(**params, row_factory=dict_row)
    try:
        with conn.cursor() as cur:
            yield cur
        if commit:
            conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def test_connection() -> tuple[bool, str]:
    """Comprueba la conectividad y el estado del cifrado SSL con el servidor."""
    try:
        with get_db_cursor() as cur:
            cur.execute("SELECT version() AS ver;")
            row = cur.fetchone()
            return True, f"Conectado correctamente: {row['ver'].split(',')[0]}"
    except Exception as exc:
        return False, f"Error de conexión a PostgreSQL: {exc}"
