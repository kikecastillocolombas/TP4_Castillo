-- =============================================================================
-- Consigna 1: Optimizar consultas sobre la tabla Pacientes agrupando por ciudad.
-- -----------------------------------------------------------------------------
-- Cuando se ejecutan consultas que filtran/agrupan por "ciudad", el motor debe
-- recorrer toda la tabla (full table scan) ya que no existe un acceso directo
-- a esa columna. La solución es crear un ÍNDICE sobre la columna ciudad: el
-- motor podrá localizar las filas mediante una estructura tipo B-tree en
-- tiempo O(log n) en lugar de O(n).
-- =============================================================================

CREATE INDEX IF NOT EXISTS idx_pacientes_ciudad
    ON Pacientes (ciudad);

-- Ejemplo de consulta que se beneficia del índice:
SELECT ciudad, COUNT(*) AS cantidad_pacientes
FROM Pacientes
GROUP BY ciudad
ORDER BY cantidad_pacientes DESC;
