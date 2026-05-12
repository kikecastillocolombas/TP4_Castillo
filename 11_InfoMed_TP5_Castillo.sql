-- =============================================================================
-- Consigna 11: Todas las consultas del médico ID = 3 durante agosto de 2024.
-- -----------------------------------------------------------------------------
-- Se filtra por id_medico = 3 y se restringe la fecha al rango [2024-08-01,
-- 2024-08-31]. Se usa BETWEEN por claridad.
-- =============================================================================

SELECT
    c.id_consulta,
    c.fecha,
    c.id_paciente,
    p.nombre AS paciente,
    c.diagnostico,
    c.snomed_codigo
FROM Consultas c
JOIN Pacientes p ON c.id_paciente = p.id_paciente
WHERE c.id_medico = 3
  AND c.fecha BETWEEN '2024-08-01' AND '2024-08-31'
ORDER BY c.fecha ASC;
