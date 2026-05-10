-- =============================================================================
-- Consigna 9: Cantidad de pacientes por sexo que viven en cada ciudad.
-- -----------------------------------------------------------------------------
-- Se hace JOIN con la tabla de referencia SexoBiologico para mostrar el sexo
-- como descripción legible ("Masculino"/"Femenino") y se agrupa por ciudad
-- y sexo.
-- =============================================================================

SELECT
    p.ciudad,
    s.descripcion AS sexo,
    COUNT(*) AS cantidad_pacientes
FROM Pacientes p
JOIN SexoBiologico s ON p.id_sexo = s.id_sexo
GROUP BY p.ciudad, s.descripcion
ORDER BY p.ciudad ASC, s.descripcion ASC;
