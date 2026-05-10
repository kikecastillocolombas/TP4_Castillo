-- =============================================================================
-- Consigna 2: Calcular la edad de los pacientes de forma dinámica.
-- -----------------------------------------------------------------------------
-- Almacenar la edad como columna física generaría datos desactualizados (la
-- edad cambia con el tiempo). La solución correcta es crear una VISTA que
-- calcule la edad en tiempo de consulta a partir de la fecha de nacimiento,
-- exponiendo además otra información relevante del paciente (sexo, dirección).
-- =============================================================================

CREATE OR REPLACE VIEW vista_pacientes_info AS
SELECT
    p.id_paciente,
    p.nombre,
    p.fecha_nacimiento,
    DATE_PART('year', AGE(CURRENT_DATE, p.fecha_nacimiento))::INT AS edad,
    s.descripcion AS sexo,
    p.numero,
    p.calle,
    p.ciudad
FROM Pacientes p
JOIN SexoBiologico s ON p.id_sexo = s.id_sexo;

-- Verificación:
SELECT * FROM vista_pacientes_info ORDER BY edad;
