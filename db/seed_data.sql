-- ============================================================================
-- Datos ficticios de prueba (Cumplimiento RGPD - Entorno académico)
-- Archivo: db/seed_data.sql
-- ============================================================================

INSERT INTO clientes (nombre, telefono, email, dni) VALUES
('Laura Morales Sánchez', '600111222', 'laura.morales@ejemplo.es', '11111111A'),
('Carlos Mendoza Ruiz', '600333444', 'carlos.mendoza@ejemplo.es', '22222222B'),
('Elena Navarro Ortiz', '600555666', 'elena.navarro@ejemplo.es', '33333333C');

INSERT INTO tecnicos (nombre, usuario_sistema, rol) VALUES
('Juan Fernández', 'jfernandez', 'Administrador'),
('Marta Gómez', 'mgomez', 'Tecnico'),
('David Torres', 'dtorres', 'Tecnico');

INSERT INTO equipos (tipo, marca, modelo, num_serie, id_cliente) VALUES
('Portátil', 'Lenovo', 'ThinkPad T14 Gen 3', 'SN-LNV-884920', 1),
('Sobremesa', 'HP', 'Pavilion Gaming TG01', 'SN-HP-339104', 1),
('Portátil', 'Apple', 'MacBook Air M2', 'SN-APL-992011', 2),
('Consola', 'Sony', 'PlayStation 5', 'SN-SNY-550192', 3);

INSERT INTO ordenes_reparacion (fecha_entrada, averia_reportada, diagnostico, estado, coste_estimado, id_equipo, id_tecnico) VALUES
('2026-10-26 09:30:00', 'No enciende tras subida de tensión, el LED de carga parpadea.', 'Placa base en cortocircuito en línea de entrada de 20V. Sustitución de MOSFET.', 'En reparacion', 135.50, 1, 1),
('2026-10-27 11:15:00', 'Se apaga a los 10 minutos de jugar por sobrecalentamiento.', 'Pasta térmica seca y disipador obstruido. Limpieza interna y cambio de pasta.', 'Finalizada', 45.00, 2, 2),
('2026-10-28 16:45:00', 'La pantalla parpadea al abrir la tapa más de 90 grados.', 'Pendiente de revisar cable flex de pantalla.', 'En diagnostico', 0.00, 3, 1),
('2026-10-29 10:00:00', 'Conector HDMI dañado físicamente, no da señal al televisor.', NULL, 'Pendiente', 85.00, 4, 3);
