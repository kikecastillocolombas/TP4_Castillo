-- =============================================================================
-- Consigna 3: Obtener nombre y edad de pacientes menores de edad.
-- -----------------------------------------------------------------------------
-- Se utiliza la vista creada en la consigna 2 para reutilizar el cálculo de
-- edad. Un menor de edad es todo paciente con edad < 18.
-- =============================================================================

SELECT
    nombre,
    edad
FROM vista_pacientes_info
WHERE edad < 18
ORDER BY edad ASC;

-- Alternativa sin usar la vista (cálculo directo):
-- SELECT nombre,
--        DATE_PART('year', AGE(CURRENT_DATE, fecha_nacimiento))::INT AS edad
-- FROM Pacientes
-- WHERE DATE_PART('year', AGE(CURRENT_DATE, fecha_nacimiento)) < 18;
