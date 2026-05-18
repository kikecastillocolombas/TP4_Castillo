-- =============================================================================
-- Consigna 20: Médico y número total de consultas realizadas a pacientes
--              menores de edad.
-- -----------------------------------------------------------------------------
-- Se calcula la edad del paciente al momento de la consulta (CURRENT_DATE)
-- y se filtran sólo aquellos con edad < 18. Se agrupa por médico.
-- =============================================================================

SELECT
    m.nombre AS medico,
    COUNT(*) AS consultas_menores
FROM Consultas c
JOIN Medicos   m ON c.id_medico   = m.id_medico
JOIN Pacientes p ON c.id_paciente = p.id_paciente
WHERE DATE_PART('year', AGE(CURRENT_DATE, p.fecha_nacimiento)) < 18
GROUP BY m.id_medico, m.nombre
ORDER BY consultas_menores DESC, m.nombre ASC;
