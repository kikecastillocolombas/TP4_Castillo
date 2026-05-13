-- =============================================================================
-- Consigna 12: Pacientes, fecha y diagnóstico de las consultas de agosto 2024.
-- -----------------------------------------------------------------------------
-- JOIN entre Consultas y Pacientes filtrando por fechas dentro de agosto 2024.
-- =============================================================================

SELECT
    p.nombre AS paciente,
    c.fecha,
    c.diagnostico
FROM Consultas c
JOIN Pacientes p ON c.id_paciente = p.id_paciente
WHERE c.fecha BETWEEN '2024-08-01' AND '2024-08-31'
ORDER BY c.fecha ASC, p.nombre ASC;
