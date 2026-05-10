-- =============================================================================
-- Consigna 7: Corregir inconsistencias en los nombres de ciudades.
-- -----------------------------------------------------------------------------
-- En la tabla Pacientes existen distintas escrituras para una misma ciudad:
--   - "Buenos Aires", "buenos aires", "Buenos aires", "Bs Aires",
--     "Buenos Aiers", "  Buenos Aires", "Buenos   Aires"
--   - "Córdoba", "Cordoba", "Córodba"
--   - "Mendoza", "Mendzoa"
--   - "Rosario", "rosario"
--
-- La corrección se hace en dos pasos:
--   1) Normalización general: TRIM + colapsar espacios múltiples + INITCAP
--      (primera letra de cada palabra en mayúscula).
--   2) Correcciones específicas para los errores de tipeo no resueltos por la
--      normalización (typos como "Cordoba" → "Córdoba").
-- =============================================================================

-- Paso 1: Quitar espacios sobrantes y normalizar mayúsculas.
UPDATE Pacientes
SET ciudad = INITCAP(REGEXP_REPLACE(TRIM(ciudad), '\s+', ' ', 'g'));

-- Paso 2: Reemplazar typos puntuales que no se corrigen con INITCAP.
UPDATE Pacientes SET ciudad = 'Buenos Aires'
    WHERE ciudad IN ('Bs Aires', 'Buenos Aiers');

UPDATE Pacientes SET ciudad = 'Córdoba'
    WHERE ciudad IN ('Cordoba', 'Córodba');

UPDATE Pacientes SET ciudad = 'Mendoza'
    WHERE ciudad = 'Mendzoa';

-- Verificación: listado de ciudades distintas tras la normalización.
SELECT DISTINCT ciudad FROM Pacientes ORDER BY ciudad;
