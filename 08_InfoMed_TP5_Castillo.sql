-- =============================================================================
-- Consigna 8: Cantidad de pacientes que viven en cada ciudad.
-- -----------------------------------------------------------------------------
-- Se agrupa por ciudad y se cuentan los pacientes. Conviene ejecutar primero
-- la corrección de la consigna 7 para que los resultados sean consistentes.
-- =============================================================================

SELECT
    ciudad,
    COUNT(*) AS cantidad_pacientes
FROM Pacientes
GROUP BY ciudad
ORDER BY cantidad_pacientes DESC, ciudad ASC;
