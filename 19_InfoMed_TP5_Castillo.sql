-- =============================================================================
-- Consigna 19: Médico y total de pacientes (distintos) a los que ha atendido.
-- -----------------------------------------------------------------------------
-- Se usa COUNT(DISTINCT id_paciente) para no contar varias veces al mismo
-- paciente atendido en distintas consultas. LEFT JOIN incluye médicos
-- que aún no atendieron a nadie (total = 0).
-- =============================================================================

SELECT
    m.nombre AS medico,
    COUNT(DISTINCT c.id_paciente) AS total_pacientes
FROM Medicos m
LEFT JOIN Consultas c ON m.id_medico = c.id_medico
GROUP BY m.id_medico, m.nombre
ORDER BY total_pacientes DESC, m.nombre ASC;
