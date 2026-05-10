-- =============================================================================
-- Consigna 6: Nombre y dirección de los pacientes que viven en Buenos Aires.
-- -----------------------------------------------------------------------------
-- Para tolerar inconsistencias en la escritura de "Buenos Aires" (mayúsculas,
-- espacios sobrantes, abreviaturas), se normalizan los valores en la cláusula
-- WHERE con LOWER y TRIM. Esta consulta es robusta incluso antes de aplicar
-- la corrección de la consigna 7.
-- =============================================================================

SELECT
    nombre,
    CONCAT(calle, ' ', numero, ', ', ciudad) AS direccion
FROM Pacientes
WHERE LOWER(TRIM(ciudad)) IN ('buenos aires', 'bs aires', 'buenos aiers');
