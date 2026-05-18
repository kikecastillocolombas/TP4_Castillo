-- =============================================================================
-- Consigna 17: Médico, paciente y número total de consultas por par
--              médico-paciente, ordenado por médico y paciente.
-- -----------------------------------------------------------------------------
-- Agrupando por (médico, paciente) se obtiene la matriz de atención.
-- =============================================================================

SELECT
    m.nombre AS medico,
    p.nombre AS paciente,
    COUNT(*) AS total_consultas
FROM Consultas c
JOIN Medicos   m ON c.id_medico   = m.id_medico
JOIN Pacientes p ON c.id_paciente = p.id_paciente
GROUP BY m.id_medico, m.nombre, p.id_paciente, p.nombre
ORDER BY m.nombre ASC, p.nombre ASC;
