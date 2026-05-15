-- =============================================================================
-- Consigna 14: Nombre de los pacientes y cantidad total de recetas recibidas.
-- -----------------------------------------------------------------------------
-- LEFT JOIN para incluir también a los pacientes sin recetas (cantidad = 0).
-- =============================================================================

SELECT
    p.nombre AS paciente,
    COUNT(r.id_receta) AS total_recetas
FROM Pacientes p
LEFT JOIN Recetas r ON p.id_paciente = r.id_paciente
GROUP BY p.id_paciente, p.nombre
ORDER BY total_recetas DESC, p.nombre ASC;
