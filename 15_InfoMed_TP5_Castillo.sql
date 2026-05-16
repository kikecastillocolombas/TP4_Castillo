-- =============================================================================
-- Consigna 15: Medicamento más recetado y cantidad de recetas para el mismo.
-- -----------------------------------------------------------------------------
-- Se ordenan los medicamentos por cantidad de recetas descendentemente y
-- se devuelve sólo la primera fila con LIMIT 1.
--
-- Nota: si hubiera empate, devolvería sólo uno. Para devolver todos los
-- empatados se usaría una subconsulta con MAX().
-- =============================================================================

SELECT
    med.nombre AS medicamento,
    COUNT(*) AS cantidad_recetas
FROM Recetas r
JOIN Medicamentos med ON r.id_medicamento = med.id_medicamento
GROUP BY med.id_medicamento, med.nombre
ORDER BY cantidad_recetas DESC
LIMIT 1;
