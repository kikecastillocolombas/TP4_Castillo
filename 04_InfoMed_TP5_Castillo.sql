-- =============================================================================
-- Consigna 4: Actualizar la dirección de Luciana Gómez.
-- -----------------------------------------------------------------------------
-- La paciente "Luciana Gómez" se mudó de Avenida Las Heras 121 a
-- Calle Corrientes 500 (ambas en Buenos Aires). Se utiliza UPDATE filtrando
-- por la dirección anterior para evitar modificar registros homónimos.
-- =============================================================================

UPDATE Pacientes
SET calle  = 'Calle Corrientes',
    numero = '500',
    ciudad = 'Buenos Aires'
WHERE nombre = 'Luciana Gómez'
  AND calle  = 'Avenida Las Heras'
  AND numero = '121';

-- Verificación del cambio:
SELECT id_paciente, nombre, calle, numero, ciudad
FROM Pacientes
WHERE nombre = 'Luciana Gómez';
