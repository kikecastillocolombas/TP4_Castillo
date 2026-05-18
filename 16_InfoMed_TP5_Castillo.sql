-- =============================================================================
-- Consigna 16: Paciente, fecha de su última consulta y diagnóstico asociado.
-- -----------------------------------------------------------------------------
-- Para cada paciente buscamos la fecha máxima en Consultas y unimos con la
-- fila correspondiente para traer el diagnóstico.
--
-- Si un paciente tuviera dos consultas en la misma (última) fecha, se
-- devolverían ambas filas; éste es el comportamiento esperado.
-- =============================================================================

SELECT
    p.nombre AS paciente,
    c.fecha AS ultima_consulta,
    c.diagnostico
FROM Pacientes p
JOIN Consultas c ON p.id_paciente = c.id_paciente
WHERE c.fecha = (
    SELECT MAX(c2.fecha)
    FROM Consultas c2
    WHERE c2.id_paciente = p.id_paciente
)
ORDER BY p.nombre ASC;
