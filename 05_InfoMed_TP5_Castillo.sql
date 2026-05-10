-- =============================================================================
-- Consigna 5: Nombre y matrícula de los médicos con especialidad id = 4.
-- -----------------------------------------------------------------------------
-- Según la tabla Especialidades, el id 4 corresponde a "Dermatología".
-- =============================================================================

SELECT
    nombre,
    matricula
FROM Medicos
WHERE especialidad_id = 4;
