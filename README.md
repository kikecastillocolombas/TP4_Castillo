<div align="center">

<img src="https://www.itba.edu.ar/wp-content/uploads/2023/03/itba-logo.png" alt="ITBA" width="220"/>

# Trabajo Práctico Nº4
### Bases de Datos, SQL y Manejo de Versiones

**Materia:** Informática Médica
**Universidad:** Instituto Tecnológico de Buenos Aires (ITBA)

</div>

---

## Integrantes del grupo

| Apellido y Nombre | Legajo |
|-------------------|--------|
| Castillo, Enrique | —      |

## Docentes

- Prof. Melina Piacentino — [@meli-piacentino](https://github.com/meli-piacentino)
- Prof. Ladeluno — [@Ladeluno](https://github.com/Ladeluno)

---

## Contenido del repositorio

```
TP4_InfoMed/
├── README.md                              ← presentación del repo
├── InfoMed_TP5_Castillo.md                ← resolución completa (Parte 1 + Parte 2)
├── base_de_datos.sql                      ← script provisto por la cátedra
├── 01_InfoMed_TP5_Castillo.sql            ← Consigna 1: índice para optimizar por ciudad
├── 02_InfoMed_TP5_Castillo.sql            ← Consigna 2: vista con edad dinámica
├── 03_InfoMed_TP5_Castillo.sql            ← Consigna 3: pacientes menores de edad
├── ...
├── 20_InfoMed_TP5_Castillo.sql            ← Consigna 20: consultas a menores por médico
└── imagenes/                              ← capturas de los outputs SQL
```

## Descripción del TP

El trabajo se divide en tres partes:

1. **Parte 1 — Bases de datos:** modelado conceptual (Entidad-Relación, notación Chen),
   mapeo al modelo relacional (Crow's foot) y análisis de normalización.
2. **Parte 2 — SQL:** veinte consultas sobre una base de datos de un centro médico,
   incluyendo creación de índices, vistas, agregados, ventanas y joins múltiples.
3. **Parte 3 — Manejo de versiones con Git/GitHub:** organización del repositorio
   con commits estructurados, branches y Pull Requests.

## Estructura de commits (Parte 3)

| Commit / Branch                                       | Contenido                                |
|-------------------------------------------------------|------------------------------------------|
| Commit inicial en `main`                              | Estructura del repo, README, base_de_datos.sql |
| Commit en `main` (consigna 3.3)                       | Archivos `01_..sql` a `10_..sql`         |
| 5 commits en `main` (consigna 3.4)                    | Archivos `11_..sql` a `15_..sql`         |
| Branch `students/castillo/TP5_16_17_18_19_20` (3.5)   | Archivos `16_..sql` a `20_..sql` (PR abierto, sin mergear) |
| Commit en `main` (consigna 3.6)                       | `InfoMed_TP5_Castillo.md` con la resolución completa |

## Cómo ejecutar las consultas

1. Abrir [SQLite Online](https://sqliteonline.com/) (o cualquier motor PostgreSQL).
2. Cargar el script `base_de_datos.sql` para crear las tablas y los datos.
3. Ejecutar cada archivo `NN_InfoMed_TP5_Castillo.sql` en orden.

> Las consultas están escritas en **dialecto PostgreSQL** (funciones `AGE`,
> `DATE_PART`, `INITCAP`, `REGEXP_REPLACE`, ventanas, vistas con `OR REPLACE`).
> Para correrlas en SQLite hay que reemplazar las funciones de fecha por
> equivalentes de `julianday()` / `strftime()`.

---

<div align="center">

_Trabajo Práctico Nº4 — Informática Médica — ITBA — 2026_

</div>
