<div align="center">

<img src="https://www.itba.edu.ar/wp-content/uploads/2023/03/itba-logo.png" alt="ITBA" width="200"/>

# Trabajo Práctico Nº4
## Bases de Datos, SQL y Manejo de Versiones

**Materia:** Informática Médica
**Alumno:** Castillo, Enrique
**Docentes:** Melina Piacentino, Ladeluno
**Institución:** Instituto Tecnológico de Buenos Aires (ITBA)

</div>

---

## Índice

- [Parte 1 — Bases de Datos](#parte-1--bases-de-datos)
  - [1. Tipo de base de datos](#1-tipo-de-base-de-datos)
  - [2. Modelo conceptual (Entidad-Relación — notación de Chen)](#2-modelo-conceptual-entidad-relación--notación-de-chen)
  - [3. Modelo relacional (notación Crow's foot)](#3-modelo-relacional-notación-crows-foot)
  - [4. Análisis de normalización](#4-análisis-de-normalización)
- [Parte 2 — SQL](#parte-2--sql)
  - [Consigna 1 a 20](#consigna-1--optimización-de-consultas-por-ciudad)

---

# Parte 1 — Bases de Datos

## 1. Tipo de base de datos

La base de datos a diseñar es:

| Criterio | Clasificación |
|----------|---------------|
| **Modelo de datos** | **Relacional** — la información se organiza en tablas (entidades) con relaciones explícitas, claves primarias y foráneas. |
| **Propósito** | **Operacional / OLTP (On-Line Transaction Processing)** — está orientada a registrar y consultar las transacciones diarias del centro de salud (altas de pacientes, emisión de recetas, consultas) en tiempo real. |
| **Dominio** | **De propósito específico** — está acotada al dominio sanitario, dando soporte a un sistema de gestión clínica. |
| **Persistencia / Acceso** | **Multiusuario, concurrente** — pensada para ser accedida simultáneamente por médicos, administrativos y otros módulos (turnos, historial, recetas). |
| **Integridad** | **ACID** — al ser relacional y operacional, debe garantizar atomicidad, consistencia, aislamiento y durabilidad para no perder ni duplicar registros clínicos. |

> **No es** una base de datos analítica (OLAP) ni un *data warehouse*, aunque puede
> servir de fuente para uno: el enunciado menciona *"estadísticas de distribución
> demográfica"*, pero esas estadísticas se obtienen a partir de la operacional.

---

## 2. Modelo conceptual (Entidad-Relación — notación de Chen)

### Entidades identificadas

| Entidad | Atributos | Clave primaria | Comentarios |
|---------|-----------|----------------|-------------|
| **Paciente** | `id_paciente`, `nombre`, `fecha_nacimiento`, `sexo_biologico`, `direccion` (compuesto: calle, número, ciudad) | `id_paciente` | El sexo se modela como entidad de referencia para evitar redundancia. |
| **SexoBiológico** | `id_sexo`, `descripcion` | `id_sexo` | Tabla de referencia con un dominio cerrado ("Masculino", "Femenino"). |
| **Médico** | `id_medico`, `nombre`, `direccion_profesional`, `matrícula` | `id_medico` | |
| **Especialidad** | `id_especialidad`, `nombre` | `id_especialidad` | Tabla de referencia (Pediatría, Cardiología, etc.). |
| **Medicamento / Tratamiento** | `id_medicamento`, `nombre` | `id_medicamento` | Incluye tanto medicamentos como tratamientos no farmacológicos (reposo, fisioterapia). |
| **Enfermedad / Diagnóstico** | `codigo_snomed`, `descripcion` | `codigo_snomed` | Codificación SNOMED CT para estandarizar diagnósticos. |
| **Consulta** | `id_consulta`, `fecha` | `id_consulta` | Entidad propia para registrar cada visita. |
| **Receta** | `id_receta`, `fecha`, `descripcion` | `id_receta` | Asocia un médico, un paciente y un medicamento/tratamiento. |

### Relaciones

| Relación | Entidades | Cardinalidad | Participación |
|----------|-----------|--------------|---------------|
| **tiene_sexo** | Paciente — SexoBiológico | N:1 | Paciente total, Sexo parcial |
| **tiene_especialidad** | Médico — Especialidad | N:1 | Médico parcial (puede no tenerla), Especialidad parcial |
| **atiende** | Médico — Paciente — Consulta | 1:N por médico y 1:N por paciente, *N:M global* | Total en ambos lados |
| **diagnostica** | Consulta — Enfermedad | N:1 | Consulta total |
| **emite** | Médico — Receta | 1:N | Médico parcial, Receta total |
| **recibe** | Paciente — Receta | 1:N | Paciente parcial, Receta total |
| **prescribe** | Receta — Medicamento | N:1 | Receta total, Medicamento parcial |

### Diagrama (notación de Chen)

> *El diagrama completo en notación Chen se encuentra en
> `imagenes/parte1_modelo_chen.png`.* A continuación se documentan las decisiones
> de diseño que sustentan el diagrama:

- **Atributos compuestos:** `direccion` se representa como atributo compuesto
  (rectángulo conectado a tres óvalos: `calle`, `numero`, `ciudad`).
- **Atributos clave:** subrayados en el diagrama (`id_paciente`, `id_medico`, etc.).
- **Tipos de participación:** doble línea para participación total (p. ej.
  Consulta debe pertenecer a un Paciente y a un Médico).
- **Cardinalidades:** se anotan en formato (mín, máx) sobre las líneas de relación.

```mermaid
%%{init: {'theme':'neutral'}}%%
flowchart TB
    P((Paciente)):::ent
    M((Médico)):::ent
    S((SexoBiológico)):::ent
    E((Especialidad)):::ent
    C((Consulta)):::ent
    R((Receta)):::ent
    MED((Medicamento)):::ent
    ENF((Enfermedad SNOMED)):::ent

    P ---|N| rTS{{tiene_sexo}}
    rTS ---|1| S
    M ---|N| rTE{{tiene_especialidad}}
    rTE ---|1| E
    C ---|N| rAtPac{{atendido_por}}
    rAtPac ---|1| P
    C ---|N| rAtMed{{realizada_por}}
    rAtMed ---|1| M
    C ---|N| rDiag{{diagnostica}}
    rDiag ---|1| ENF
    R ---|N| rEmite{{emite}}
    rEmite ---|1| M
    R ---|N| rRec{{recibe}}
    rRec ---|1| P
    R ---|N| rPresc{{prescribe}}
    rPresc ---|1| MED

    classDef ent fill:#dbe9ff,stroke:#1a4ea3,stroke-width:2px;
```

> ⚠️ Mermaid no soporta la notación Chen de forma nativa: el diagrama anterior
> es una aproximación esquemática. La entrega formal incluye el diagrama Chen
> dibujado a mano / en draw.io en `imagenes/parte1_modelo_chen.png`.

![Modelo conceptual — Chen](imagenes/parte1_modelo_chen.png)

---

## 3. Modelo relacional (notación Crow's foot)

Mapeo del modelo conceptual al modelo relacional aplicando las reglas estándar:

- Cada entidad se convierte en una tabla.
- Cada relación N:1 se materializa como **clave foránea** en el lado N.
- La relación N:M (Médico ↔ Paciente vía Consulta) se mantiene reificada en la
  tabla **Consulta**.
- Los atributos compuestos (`direccion`) se aplanan en columnas simples
  (`calle`, `numero`, `ciudad`).

### Esquema relacional

```text
SexoBiologico  ( id_sexo PK, descripcion UK )
Especialidad   ( id_especialidad PK, nombre UK )
Medicamento    ( id_medicamento PK, nombre UK )
Enfermedad     ( codigo_snomed PK, descripcion )

Paciente       ( id_paciente PK,
                 nombre, fecha_nacimiento,
                 id_sexo FK → SexoBiologico,
                 calle, numero, ciudad )

Medico         ( id_medico PK, nombre,
                 id_especialidad FK → Especialidad,
                 telefono, email, matricula )

Consulta       ( id_consulta PK,
                 id_paciente FK → Paciente,
                 id_medico   FK → Medico,
                 fecha,
                 codigo_snomed FK → Enfermedad,
                 tratamiento )

Receta         ( id_receta PK,
                 fecha,
                 id_medico      FK → Medico,
                 id_paciente    FK → Paciente,
                 id_medicamento FK → Medicamento,
                 descripcion )
```

### Diagrama Crow's foot

```mermaid
erDiagram
    SEXO_BIOLOGICO  ||--o{ PACIENTE       : "clasifica"
    ESPECIALIDAD    ||--o{ MEDICO         : "agrupa"
    PACIENTE        ||--o{ CONSULTA       : "tiene"
    MEDICO          ||--o{ CONSULTA       : "realiza"
    ENFERMEDAD      ||--o{ CONSULTA       : "diagnostica"
    PACIENTE        ||--o{ RECETA         : "recibe"
    MEDICO          ||--o{ RECETA         : "emite"
    MEDICAMENTO     ||--o{ RECETA         : "prescribe"

    SEXO_BIOLOGICO {
        int id_sexo PK
        varchar descripcion UK
    }
    ESPECIALIDAD {
        int id_especialidad PK
        varchar nombre UK
    }
    MEDICAMENTO {
        int id_medicamento PK
        varchar nombre UK
    }
    ENFERMEDAD {
        bigint codigo_snomed PK
        varchar descripcion
    }
    PACIENTE {
        int id_paciente PK
        varchar nombre
        date fecha_nacimiento
        int id_sexo FK
        varchar numero
        varchar calle
        varchar ciudad
    }
    MEDICO {
        int id_medico PK
        varchar nombre
        int id_especialidad FK
        varchar telefono
        varchar email
        int matricula
    }
    CONSULTA {
        int id_consulta PK
        int id_paciente FK
        int id_medico FK
        date fecha
        bigint codigo_snomed FK
        text tratamiento
    }
    RECETA {
        int id_receta PK
        date fecha
        int id_medico FK
        int id_paciente FK
        int id_medicamento FK
        text descripcion
    }
```

### Cardinalidades mínimas y máximas

| Relación | Lado izquierdo | Lado derecho |
|----------|----------------|--------------|
| Sexo ↔ Paciente | (1,1) — un paciente tiene exactamente un sexo | (0,N) — un sexo puede no tener pacientes o tener muchos |
| Especialidad ↔ Médico | (0,1) — un médico puede no tener especialidad asignada | (0,N) |
| Paciente ↔ Consulta | (0,N) — un paciente puede no tener consultas | (1,1) — toda consulta es de un paciente |
| Médico ↔ Consulta | (0,N) | (1,1) |
| Enfermedad ↔ Consulta | (0,N) | (0,1) — una consulta puede no tener diagnóstico aún |
| Medicamento ↔ Receta | (0,N) | (1,1) |
| Paciente ↔ Receta | (0,N) | (1,1) |
| Médico ↔ Receta | (0,N) | (1,1) |

![Modelo relacional — Crow's foot](imagenes/parte1_modelo_relacional.png)

---

## 4. Análisis de normalización

### Caso 1 — `PacienteInfo (PacienteID, Nombre, Teléfonos)` con teléfonos `"1111, 2222"`

**Forma normal violada: 1FN (Primera Forma Normal).**

**Justificación:** la 1FN exige que cada atributo contenga un valor **atómico**
(no descomponible) y que no haya conjuntos o listas. En la fila del paciente 1
el atributo `Teléfonos` contiene dos valores ("1111" y "2222") concatenados en
una sola celda; eso lo convierte en un atributo **multivaluado**.

**Solución:** sacar `Teléfonos` a una tabla aparte con clave compuesta:

```
Paciente   ( PacienteID PK, Nombre )
Telefono   ( PacienteID FK, Telefono, PRIMARY KEY (PacienteID, Telefono) )
```

---

### Caso 2 — `PacienteInfo (PacienteID, Ciudad, CódigoPostal)`

**Forma normal violada: 3FN (Tercera Forma Normal).**

**Justificación:** una relación está en 3FN si está en 2FN y **ningún atributo
no clave depende transitivamente** de la clave primaria. En este caso:

- `PacienteID → Ciudad` (la PK determina la ciudad)
- `Ciudad → CódigoPostal` (la ciudad determina el CP — al menos en el modelo
  asumido por la tabla)
- Por transitividad: `PacienteID → CódigoPostal`

Esa dependencia transitiva genera redundancia: si dos pacientes viven en
"CABA", el código postal "1000" se almacena dos veces y se podría desincronizar.

**Solución:** sacar la relación `Ciudad → CódigoPostal` a otra tabla:

```
Paciente   ( PacienteID PK, Ciudad FK → Ciudad )
Ciudad     ( Ciudad PK, CódigoPostal )
```

---

### Caso 3 — `AtencionPacienteMedico (PacienteID, MédicoID, NombrePaciente, Especialidad)` con PK compuesta (PacienteID, MédicoID)

**Forma normal violada: 2FN (Segunda Forma Normal).**

**Justificación:** la 2FN exige que cada atributo no clave dependa de la **clave
primaria completa** (cuando es compuesta), no de una parte. Aquí:

- `NombrePaciente` depende sólo de `PacienteID` (dependencia parcial).
- `Especialidad` depende sólo de `MédicoID` (dependencia parcial).

Como hay atributos que dependen de **parte** de la clave compuesta, la
relación no está en 2FN.

**Solución:** descomponer en tres tablas:

```
Paciente             ( PacienteID PK, NombrePaciente )
Medico               ( MédicoID  PK, Especialidad )
AtencionPacienteMedico ( PacienteID FK, MédicoID FK, PRIMARY KEY (PacienteID, MédicoID) )
```

---

### Caso 4 — `ConsultasPaciente (PacienteID, Enfermedad, Medicamento)` con las cuatro filas listadas

**Forma normal violada: 4FN (Cuarta Forma Normal).**

**Justificación:** la 4FN trata las **dependencias multivaluadas** (MVD). En la
tabla del enunciado se observa que para el paciente `1`:

- Enfermedades: {Gripe, Diabetes}
- Medicamentos: {Paracetamol, Ibuprofeno}

Y aparecen **todas las combinaciones cruzadas** (Gripe-Paracetamol,
Gripe-Ibuprofeno, Diabetes-Paracetamol, Diabetes-Ibuprofeno). Eso evidencia que
las enfermedades y los medicamentos de un paciente son **independientes entre
sí**: hay dos MVD independientes `PacienteID →→ Enfermedad` y
`PacienteID →→ Medicamento`. La tabla está en BCNF (no hay dependencias
funcionales no triviales) pero **no está en 4FN** porque mezcla dos MVD
independientes en una sola relación.

**Solución:** separar las dos MVD en dos tablas distintas:

```
PacienteEnfermedad   ( PacienteID, Enfermedad,  PK (PacienteID, Enfermedad) )
PacienteMedicamento  ( PacienteID, Medicamento, PK (PacienteID, Medicamento) )
```

---

# Parte 2 — SQL

> Los outputs mostrados corresponden a la ejecución de cada query sobre la
> base de datos provista (`base_de_datos.sql`) usando
> [sqliteonline.com](https://sqliteonline.com/) con motor PostgreSQL. Las
> capturas están en `imagenes/`.

## Consigna 1 — Optimización de consultas por ciudad

```sql
CREATE INDEX IF NOT EXISTS idx_pacientes_ciudad
    ON Pacientes (ciudad);

SELECT ciudad, COUNT(*) AS cantidad_pacientes
FROM Pacientes
GROUP BY ciudad
ORDER BY cantidad_pacientes DESC;
```

**Explicación:** sin índice, agrupar/filtrar por `ciudad` exige recorrer toda
la tabla (*full scan*). Al crear un índice B-tree sobre la columna, el motor
localiza las filas que comparten un mismo valor de `ciudad` en tiempo
O(log n) y puede ejecutar agrupaciones mucho más eficientemente. El índice
también acelera consultas `WHERE ciudad = '...'` y joins por ciudad.

![Output consigna 1](imagenes/01_output.png)

---

## Consigna 2 — Edad calculada dinámicamente

```sql
CREATE OR REPLACE VIEW vista_pacientes_info AS
SELECT
    p.id_paciente,
    p.nombre,
    p.fecha_nacimiento,
    DATE_PART('year', AGE(CURRENT_DATE, p.fecha_nacimiento))::INT AS edad,
    s.descripcion AS sexo,
    p.numero,
    p.calle,
    p.ciudad
FROM Pacientes p
JOIN SexoBiologico s ON p.id_sexo = s.id_sexo;

SELECT * FROM vista_pacientes_info ORDER BY edad;
```

**Explicación:** se descarta almacenar la edad como columna física porque
quedaría desactualizada a cada cumpleaños. La solución correcta es una
**vista** que la calcula al vuelo a partir de `fecha_nacimiento`. La vista
expone también el sexo (de la tabla de referencia) y la dirección.

![Output consigna 2](imagenes/02_output.png)

---

## Consigna 3 — Pacientes menores de edad

```sql
SELECT nombre, edad
FROM vista_pacientes_info
WHERE edad < 18
ORDER BY edad ASC;
```

**Explicación:** se reutiliza la vista de la consigna 2. Un paciente es menor
de edad si su edad calculada es estrictamente menor a 18.

![Output consigna 3](imagenes/03_output.png)

---

## Consigna 4 — Actualizar dirección de Luciana Gómez

```sql
UPDATE Pacientes
SET calle  = 'Calle Corrientes',
    numero = '500',
    ciudad = 'Buenos Aires'
WHERE nombre = 'Luciana Gómez'
  AND calle  = 'Avenida Las Heras'
  AND numero = '121';
```

**Explicación:** se filtra no sólo por nombre sino también por la dirección
anterior para evitar afectar a otros pacientes homónimos. Se actualizan las
tres columnas que cambian.

![Output consigna 4](imagenes/04_output.png)

---

## Consigna 5 — Médicos de la especialidad 4

```sql
SELECT nombre, matricula
FROM Medicos
WHERE especialidad_id = 4;
```

**Explicación:** la especialidad con `id = 4` corresponde a *Dermatología*.

![Output consigna 5](imagenes/05_output.png)

---

## Consigna 6 — Pacientes de Buenos Aires

```sql
SELECT nombre,
       CONCAT(calle, ' ', numero, ', ', ciudad) AS direccion
FROM Pacientes
WHERE LOWER(TRIM(ciudad)) IN ('buenos aires', 'bs aires', 'buenos aiers');
```

**Explicación:** los nombres de ciudad en la base de datos son inconsistentes
(mayúsculas, espacios y typos). Se normaliza en la cláusula `WHERE` para
capturar todas las variantes que se refieren a Buenos Aires.

![Output consigna 6](imagenes/06_output.png)

---

## Consigna 7 — Corregir inconsistencias en ciudades

```sql
-- Paso 1: trim + colapsar espacios múltiples + capitalizar
UPDATE Pacientes
SET ciudad = INITCAP(REGEXP_REPLACE(TRIM(ciudad), '\s+', ' ', 'g'));

-- Paso 2: corregir typos puntuales
UPDATE Pacientes SET ciudad = 'Buenos Aires'
    WHERE ciudad IN ('Bs Aires', 'Buenos Aiers');
UPDATE Pacientes SET ciudad = 'Córdoba'
    WHERE ciudad IN ('Cordoba', 'Córodba');
UPDATE Pacientes SET ciudad = 'Mendoza'
    WHERE ciudad = 'Mendzoa';

SELECT DISTINCT ciudad FROM Pacientes ORDER BY ciudad;
```

**Explicación:** la limpieza se hace en dos fases. La primera normaliza
formato (espacios, mayúsculas). La segunda corrige errores de tipeo que
`INITCAP` no detecta. Tras aplicar ambos pasos quedan sólo seis ciudades
distintas: *Buenos Aires, Córdoba, Mendoza, Rosario, Santa Fe* (las
oficialmente registradas en los datos).

![Output consigna 7](imagenes/07_output.png)

---

## Consigna 8 — Cantidad de pacientes por ciudad

```sql
SELECT ciudad, COUNT(*) AS cantidad_pacientes
FROM Pacientes
GROUP BY ciudad
ORDER BY cantidad_pacientes DESC, ciudad ASC;
```

**Explicación:** un simple `GROUP BY`. Conviene ejecutarse *después* de la
consigna 7 para no fragmentar el conteo de una misma ciudad escrita de
distintas formas.

![Output consigna 8](imagenes/08_output.png)

---

## Consigna 9 — Pacientes por sexo en cada ciudad

```sql
SELECT p.ciudad,
       s.descripcion AS sexo,
       COUNT(*) AS cantidad_pacientes
FROM Pacientes p
JOIN SexoBiologico s ON p.id_sexo = s.id_sexo
GROUP BY p.ciudad, s.descripcion
ORDER BY p.ciudad ASC, s.descripcion ASC;
```

**Explicación:** se hace JOIN con la tabla de referencia para mostrar el
sexo como descripción legible. Se agrupa por par (ciudad, sexo).

![Output consigna 9](imagenes/09_output.png)

---

## Consigna 10 — Recetas emitidas por cada médico

```sql
SELECT m.id_medico, m.nombre, COUNT(r.id_receta) AS total_recetas
FROM Medicos m
LEFT JOIN Recetas r ON m.id_medico = r.id_medico
GROUP BY m.id_medico, m.nombre
ORDER BY total_recetas DESC, m.nombre ASC;
```

**Explicación:** se usa `LEFT JOIN` para que también aparezcan médicos que
no emitieron recetas (con cuenta 0).

![Output consigna 10](imagenes/10_output.png)

---

## Consigna 11 — Consultas del médico 3 en agosto 2024

```sql
SELECT c.id_consulta, c.fecha, c.id_paciente, p.nombre AS paciente,
       c.diagnostico, c.snomed_codigo
FROM Consultas c
JOIN Pacientes p ON c.id_paciente = p.id_paciente
WHERE c.id_medico = 3
  AND c.fecha BETWEEN '2024-08-01' AND '2024-08-31'
ORDER BY c.fecha ASC;
```

**Explicación:** se filtra por médico y rango de fechas con `BETWEEN`. Se
hace JOIN para mostrar el nombre del paciente.

![Output consigna 11](imagenes/11_output.png)

---

## Consigna 12 — Consultas de agosto 2024 (paciente, fecha, diagnóstico)

```sql
SELECT p.nombre AS paciente, c.fecha, c.diagnostico
FROM Consultas c
JOIN Pacientes p ON c.id_paciente = p.id_paciente
WHERE c.fecha BETWEEN '2024-08-01' AND '2024-08-31'
ORDER BY c.fecha ASC, p.nombre ASC;
```

![Output consigna 12](imagenes/12_output.png)

---

## Consigna 13 — Medicamentos recetados más de una vez por el médico 2

```sql
SELECT med.nombre AS medicamento, COUNT(*) AS veces_recetado
FROM Recetas r
JOIN Medicamentos med ON r.id_medicamento = med.id_medicamento
WHERE r.id_medico = 2
GROUP BY med.id_medicamento, med.nombre
HAVING COUNT(*) > 1
ORDER BY veces_recetado DESC, med.nombre ASC;
```

**Explicación:** se filtra el médico, se agrupa por medicamento y se usa
`HAVING` para conservar sólo los grupos con más de una receta.

![Output consigna 13](imagenes/13_output.png)

---

## Consigna 14 — Total de recetas por paciente

```sql
SELECT p.nombre AS paciente, COUNT(r.id_receta) AS total_recetas
FROM Pacientes p
LEFT JOIN Recetas r ON p.id_paciente = r.id_paciente
GROUP BY p.id_paciente, p.nombre
ORDER BY total_recetas DESC, p.nombre ASC;
```

**Explicación:** `LEFT JOIN` para incluir pacientes sin recetas.

![Output consigna 14](imagenes/14_output.png)

---

## Consigna 15 — Medicamento más recetado

```sql
SELECT med.nombre AS medicamento, COUNT(*) AS cantidad_recetas
FROM Recetas r
JOIN Medicamentos med ON r.id_medicamento = med.id_medicamento
GROUP BY med.id_medicamento, med.nombre
ORDER BY cantidad_recetas DESC
LIMIT 1;
```

**Explicación:** se ordena descendentemente por cantidad y se conserva sólo
el primero con `LIMIT 1`. Si pudiera haber empates y se quisieran todos los
ganadores, se reemplazaría por una subconsulta con `MAX()`.

![Output consigna 15](imagenes/15_output.png)

---

## Consigna 16 — Paciente, fecha de la última consulta y diagnóstico

```sql
SELECT p.nombre AS paciente, c.fecha AS ultima_consulta, c.diagnostico
FROM Pacientes p
JOIN Consultas c ON p.id_paciente = c.id_paciente
WHERE c.fecha = (
    SELECT MAX(c2.fecha)
    FROM Consultas c2
    WHERE c2.id_paciente = p.id_paciente
)
ORDER BY p.nombre ASC;
```

**Explicación:** subconsulta correlacionada — para cada paciente se busca su
fecha de consulta máxima y se trae la fila correspondiente.

![Output consigna 16](imagenes/16_output.png)

---

## Consigna 17 — Médico, paciente y total de consultas por par

```sql
SELECT m.nombre AS medico, p.nombre AS paciente, COUNT(*) AS total_consultas
FROM Consultas c
JOIN Medicos m   ON c.id_medico   = m.id_medico
JOIN Pacientes p ON c.id_paciente = p.id_paciente
GROUP BY m.id_medico, m.nombre, p.id_paciente, p.nombre
ORDER BY m.nombre ASC, p.nombre ASC;
```

![Output consigna 17](imagenes/17_output.png)

---

## Consigna 18 — Medicamento, total de recetas, médico y paciente

```sql
SELECT med.nombre AS medicamento,
       COUNT(*) OVER (PARTITION BY med.id_medicamento) AS total_recetas_medicamento,
       m.nombre AS medico,
       p.nombre AS paciente,
       r.fecha
FROM Recetas r
JOIN Medicamentos med ON r.id_medicamento = med.id_medicamento
JOIN Medicos       m  ON r.id_medico      = m.id_medico
JOIN Pacientes     p  ON r.id_paciente    = p.id_paciente
ORDER BY total_recetas_medicamento DESC,
         med.nombre, m.nombre, p.nombre;
```

**Explicación:** se usa una función ventana `COUNT() OVER (PARTITION BY ...)`
para añadir, en cada fila, el total global de recetas de ese medicamento
sin colapsar el detalle individual de cada receta.

![Output consigna 18](imagenes/18_output.png)

---

## Consigna 19 — Médico y total de pacientes atendidos (distintos)

```sql
SELECT m.nombre AS medico, COUNT(DISTINCT c.id_paciente) AS total_pacientes
FROM Medicos m
LEFT JOIN Consultas c ON m.id_medico = c.id_medico
GROUP BY m.id_medico, m.nombre
ORDER BY total_pacientes DESC, m.nombre ASC;
```

**Explicación:** `COUNT(DISTINCT id_paciente)` para no contar dos veces al
mismo paciente que tuvo varias consultas con el mismo médico. `LEFT JOIN`
incluye médicos sin consultas (total = 0).

![Output consigna 19](imagenes/19_output.png)

---

## Consigna 20 — Consultas a pacientes menores de edad por médico

```sql
SELECT m.nombre AS medico, COUNT(*) AS consultas_menores
FROM Consultas c
JOIN Medicos   m ON c.id_medico   = m.id_medico
JOIN Pacientes p ON c.id_paciente = p.id_paciente
WHERE DATE_PART('year', AGE(CURRENT_DATE, p.fecha_nacimiento)) < 18
GROUP BY m.id_medico, m.nombre
ORDER BY consultas_menores DESC, m.nombre ASC;
```

**Explicación:** se calcula la edad al momento de la consulta usando
`AGE(CURRENT_DATE, fecha_nacimiento)` y se filtran sólo menores. Se agrupa
por médico.

![Output consigna 20](imagenes/20_output.png)

---

<div align="center">

_Fin del Trabajo Práctico — Castillo, Enrique — ITBA 2026_

</div>
