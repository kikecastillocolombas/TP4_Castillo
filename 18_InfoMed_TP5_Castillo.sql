-- =============================================================================
-- Consigna 18: Medicamento, total de recetas, médico y paciente.
-- -----------------------------------------------------------------------------
-- Se necesita listar cada receta junto con:
--   - nombre del medicamento
--   - total global de recetas emitidas para ese medicamento
--   - médico que la recetó
--   - paciente al que se le recetó
-- Ordenado por total de recetas en orden descendente.
--
-- Se utiliza una función ventana COUNT() OVER (PARTITION BY id_medicamento)
-- para añadir el total de recetas del medicamento sin perder el detalle de
-- cada receta individual.
-- =============================================================================

SELECT
    med.nombre AS medicamento,
    COUNT(*) OVER (PARTITION BY med.id_medicamento) AS total_recetas_medicamento,
    m.nombre   AS medico,
    p.nombre   AS paciente,
    r.fecha
FROM Recetas r
JOIN Medicamentos med ON r.id_medicamento = med.id_medicamento
JOIN Medicos       m  ON r.id_medico      = m.id_medico
JOIN Pacientes     p  ON r.id_paciente    = p.id_paciente
ORDER BY total_recetas_medicamento DESC,
         med.nombre ASC,
         m.nombre   ASC,
         p.nombre   ASC;
