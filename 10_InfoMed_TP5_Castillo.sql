-- =============================================================================
-- Consigna 10: Cantidad de recetas emitidas por cada médico.
-- -----------------------------------------------------------------------------
-- Se utiliza LEFT JOIN para incluir también a los médicos que no han emitido
-- ninguna receta (aparecerán con cantidad = 0).
-- =============================================================================

SELECT
    m.id_medico,
    m.nombre,
    COUNT(r.id_receta) AS total_recetas
FROM Medicos m
LEFT JOIN Recetas r ON m.id_medico = r.id_medico
GROUP BY m.id_medico, m.nombre
ORDER BY total_recetas DESC, m.nombre ASC;
