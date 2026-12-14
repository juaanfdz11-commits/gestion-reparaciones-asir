from app.database import get_db_cursor

ESTADOS_VALIDOS = (
    "Pendiente",
    "En diagnostico",
    "En reparacion",
    "Finalizada",
    "Entregada",
    "Cancelada",
)


# ============================================================================
# CLIENTES
# ============================================================================

def listar_clientes(filtro: str = "") -> list[dict]:
    query = """
        SELECT id_cliente, nombre, telefono, email, dni
        FROM clientes
        WHERE nombre ILIKE %s OR dni ILIKE %s OR telefono ILIKE %s
        ORDER BY id_cliente DESC;
    """
    patron = f"%{filtro.strip()}%"
    with get_db_cursor() as cur:
        cur.execute(query, (patron, patron, patron))
        return cur.fetchall()


def crear_cliente(nombre: str, telefono: str, email: str, dni: str) -> int:
    if not nombre.strip() or not telefono.strip() or not dni.strip():
        raise ValueError("Nombre, teléfono y DNI son campos obligatorios.")

    query = """
        INSERT INTO clientes (nombre, telefono, email, dni)
        VALUES (%s, %s, %s, %s)
        RETURNING id_cliente;
    """
    email_limpio = email.strip() if email and email.strip() else None
    with get_db_cursor(commit=True) as cur:
        cur.execute(query, (nombre.strip(), telefono.strip(), email_limpio, dni.strip().upper()))
        return cur.fetchone()["id_cliente"]


# ============================================================================
# EQUIPOS
# ============================================================================

def listar_equipos(filtro: str = "") -> list[dict]:
    query = """
        SELECT e.id_equipo, e.tipo, e.marca, e.modelo, e.num_serie,
               e.id_cliente, c.nombre AS nombre_cliente, c.dni AS dni_cliente
        FROM equipos e
        INNER JOIN clientes c ON e.id_cliente = c.id_cliente
        WHERE e.num_serie ILIKE %s OR e.marca ILIKE %s OR e.modelo ILIKE %s OR c.nombre ILIKE %s
        ORDER BY e.id_equipo DESC;
    """
    patron = f"%{filtro.strip()}%"
    with get_db_cursor() as cur:
        cur.execute(query, (patron, patron, patron, patron))
        return cur.fetchall()


def crear_equipo(tipo: str, marca: str, modelo: str, num_serie: str, id_cliente: int) -> int:
    if not all([tipo.strip(), marca.strip(), modelo.strip(), num_serie.strip()]):
        raise ValueError("Todos los datos del equipo y el número de serie son obligatorios.")

    query = """
        INSERT INTO equipos (tipo, marca, modelo, num_serie, id_cliente)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING id_equipo;
    """
    with get_db_cursor(commit=True) as cur:
        cur.execute(
            query,
            (tipo.strip(), marca.strip(), modelo.strip(), num_serie.strip().upper(), int(id_cliente)),
        )
        return cur.fetchone()["id_equipo"]


# ============================================================================
# TECNICOS
# ============================================================================

def listar_tecnicos() -> list[dict]:
    query = "SELECT id_tecnico, nombre, usuario_sistema, rol FROM tecnicos ORDER BY nombre ASC;"
    with get_db_cursor() as cur:
        cur.execute(query)
        return cur.fetchall()


# ============================================================================
# ORDENES DE REPARACION
# ============================================================================

def listar_ordenes(estado: str = "Todos", filtro: str = "") -> list[dict]:
    condiciones = ["(c.nombre ILIKE %s OR e.num_serie ILIKE %s OR o.averia_reportada ILIKE %s)"]
    patron = f"%{filtro.strip()}%"
    params: list = [patron, patron, patron]

    if estado and estado != "Todos":
        condiciones.append("o.estado = %s")
        params.append(estado)

    where_sql = " AND ".join(condiciones)
    query = f"""
        SELECT o.id_orden,
               TO_CHAR(o.fecha_entrada, 'DD/MM/YYYY HH24:MI') AS fecha_entrada,
               o.averia_reportada,
               COALESCE(o.diagnostico, '') AS diagnostico,
               o.estado,
               o.coste_estimado,
               e.id_equipo,
               (e.tipo || ' ' || e.marca || ' ' || e.modelo || ' [' || e.num_serie || ']') AS equipo_info,
               c.nombre AS cliente_nombre,
               t.id_tecnico,
               t.nombre AS tecnico_nombre
        FROM ordenes_reparacion o
        INNER JOIN equipos e ON o.id_equipo = e.id_equipo
        INNER JOIN clientes c ON e.id_cliente = c.id_cliente
        INNER JOIN tecnicos t ON o.id_tecnico = t.id_tecnico
        WHERE {where_sql}
        ORDER BY o.id_orden DESC;
    """
    with get_db_cursor() as cur:
        cur.execute(query, tuple(params))
        return cur.fetchall()


def crear_orden(averia_reportada: str, coste_estimado: float, id_equipo: int, id_tecnico: int) -> int:
    if not averia_reportada.strip():
        raise ValueError("Debes describir la avería reportada.")
    if float(coste_estimado) < 0:
        raise ValueError("El coste estimado no puede ser negativo.")

    query = """
        INSERT INTO ordenes_reparacion (averia_reportada, coste_estimado, id_equipo, id_tecnico)
        VALUES (%s, %s, %s, %s)
        RETURNING id_orden;
    """
    with get_db_cursor(commit=True) as cur:
        cur.execute(query, (averia_reportada.strip(), float(coste_estimado), int(id_equipo), int(id_tecnico)))
        return cur.fetchone()["id_orden"]


def actualizar_orden(id_orden: int, estado: str, diagnostico: str, coste_estimado: float) -> None:
    if estado not in ESTADOS_VALIDOS:
        raise ValueError(f"Estado no válido. Debe ser uno de: {', '.join(ESTADOS_VALIDOS)}")
    if float(coste_estimado) < 0:
        raise ValueError("El coste estimado no puede ser negativo.")

    query = """
        UPDATE ordenes_reparacion
        SET estado = %s,
            diagnostico = %s,
            coste_estimado = %s
        WHERE id_orden = %s;
    """
    diag_limpio = diagnostico.strip() if diagnostico and diagnostico.strip() else None
    with get_db_cursor(commit=True) as cur:
        cur.execute(query, (estado, diag_limpio, float(coste_estimado), int(id_orden)))
