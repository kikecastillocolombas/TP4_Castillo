-- =============================================================================
-- Consigna 13: Medicamentos prescritos más de una vez por el médico ID = 2.
-- -----------------------------------------------------------------------------
-- Se agrupan las recetas por medicamento y se filtra con HAVING para
-- quedarse sólo con los que tienen más de una prescripción del médico 2.
-- =============================================================================

SELECT
    med.nombre AS medicamento,
    COUNT(*) AS veces_recetado
FROM Recetas r
JOIN Medicamentos med ON r.id_medicamento = med.id_medicamento
WHERE r.id_medico = 2
GROUP BY med.id_medicamento, med.nombre
HAVING COUNT(*) > 1
ORDER BY veces_recetado DESC, med.nombre ASC;
