-- ============================================================================
-- PROYECTO INTERMODULAR ASIR: Gestión de Órdenes de Reparación
-- Autor: Juan Fernández Cascado
-- Archivo: db/schema.sql
-- ============================================================================

DROP TABLE IF EXISTS ordenes_reparacion CASCADE;
DROP TABLE IF EXISTS equipos CASCADE;
DROP TABLE IF EXISTS tecnicos CASCADE;
DROP TABLE IF EXISTS clientes CASCADE;

CREATE TABLE clientes (
    id_cliente SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    telefono VARCHAR(20) NOT NULL,
    email VARCHAR(120) UNIQUE,
    dni VARCHAR(15) UNIQUE NOT NULL
);

CREATE TABLE equipos (
    id_equipo SERIAL PRIMARY KEY,
    tipo VARCHAR(50) NOT NULL,
    marca VARCHAR(50) NOT NULL,
    modelo VARCHAR(80) NOT NULL,
    num_serie VARCHAR(100) UNIQUE NOT NULL,
    id_cliente INT NOT NULL,
    CONSTRAINT fk_equipo_cliente
        FOREIGN KEY (id_cliente) REFERENCES clientes (id_cliente)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE TABLE tecnicos (
    id_tecnico SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    usuario_sistema VARCHAR(50) UNIQUE NOT NULL,
    rol VARCHAR(30) NOT NULL DEFAULT 'Tecnico',
    CONSTRAINT chk_rol_tecnico CHECK (rol IN ('Administrador', 'Tecnico', 'Recepcion'))
);

CREATE TABLE ordenes_reparacion (
    id_orden SERIAL PRIMARY KEY,
    fecha_entrada TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    averia_reportada TEXT NOT NULL,
    diagnostico TEXT,
    estado VARCHAR(30) NOT NULL DEFAULT 'Pendiente',
    coste_estimado NUMERIC(10, 2) DEFAULT 0.00,
    id_equipo INT NOT NULL,
    id_tecnico INT NOT NULL,
    CONSTRAINT chk_estado_orden
        CHECK (estado IN ('Pendiente', 'En diagnostico', 'En reparacion', 'Finalizada', 'Entregada', 'Cancelada')),
    CONSTRAINT chk_coste_positivo CHECK (coste_estimado >= 0),
    CONSTRAINT fk_orden_equipo
        FOREIGN KEY (id_equipo) REFERENCES equipos (id_equipo)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_orden_tecnico
        FOREIGN KEY (id_tecnico) REFERENCES tecnicos (id_tecnico)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE INDEX idx_clientes_dni ON clientes(dni);
CREATE INDEX idx_equipos_num_serie ON equipos(num_serie);
CREATE INDEX idx_ordenes_estado ON ordenes_reparacion(estado);
