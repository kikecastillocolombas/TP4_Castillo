"""
Carga base_de_datos.sql en SQLite y ejecuta las 20 queries del TP,
guardando cada output como una imagen PNG estilo "tabla de SQL".

Las queries originales estan en dialecto PostgreSQL; aqui se adaptan
a SQLite (DATE_PART/AGE -> julianday(), INITCAP -> UDF, REGEXP_REPLACE -> UDF,
CONCAT -> ||, CURRENT_DATE -> date('now')).

Para que los resultados de las consignas de menores (3, 20) sean
estables, se fija una "fecha actual" simulada en 2024-09-30 (despues
de los datos de las consultas existentes en la base).
"""

import os
import re
import sqlite3
from datetime import date

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(__file__)
ROOT = os.path.dirname(HERE)
SQL_PATH = os.path.join(ROOT, "base_de_datos.sql")
OUT_DIR  = HERE

# "Fecha actual" simulada: posterior a todas las fechas presentes en la BD,
# de manera que los menores se calculen como en el momento de la entrega.
FAKE_TODAY = date(2026, 5, 18)

# ============================================================================
# UDFs para emular funciones PostgreSQL en SQLite
# ============================================================================
def udf_age_years(fecha_nac):
    if fecha_nac is None:
        return None
    try:
        d = date.fromisoformat(fecha_nac[:10])
    except Exception:
        return None
    today = FAKE_TODAY
    years = today.year - d.year - ((today.month, today.day) < (d.month, d.day))
    return years

def udf_initcap(s):
    if s is None:
        return None
    return " ".join(w.capitalize() for w in s.split(" "))

def udf_regex_replace(s, pat, repl):
    if s is None:
        return None
    return re.sub(pat, repl, s)

# ============================================================================
# Adaptar el script de creacion a SQLite
# ============================================================================
def adapt_schema_to_sqlite(sql_text):
    s = sql_text
    s = s.replace("SERIAL PRIMARY KEY", "INTEGER PRIMARY KEY AUTOINCREMENT")
    # SQLite no permite la palabra clave DEFAULT dentro de VALUES (...) en INSERTs.
    # La cambiamos a NULL: para columnas INTEGER PRIMARY KEY AUTOINCREMENT,
    # NULL hace que SQLite asigne el siguiente id automaticamente.
    s = re.sub(r"\(\s*DEFAULT\s*,", "(NULL,", s)
    return s

# ============================================================================
# Setup de la BD en memoria
# ============================================================================
con = sqlite3.connect(":memory:")
con.create_function("age_years",       1, udf_age_years)
con.create_function("INITCAP",         1, udf_initcap)
con.create_function("REGEXP_REPLACE",  3, udf_regex_replace)
con.execute("PRAGMA foreign_keys = ON;")

with open(SQL_PATH, "r", encoding="utf-8") as f:
    schema_sql = adapt_schema_to_sqlite(f.read())

con.executescript(schema_sql)
con.commit()

# ============================================================================
# Definimos las 20 queries adaptadas a SQLite + un titulo descriptivo.
# Las consignas que modifican estado (UPDATE / CREATE INDEX / CREATE VIEW)
# se ejecutan y luego se muestra una consulta de verificacion del cambio.
# ============================================================================

QUERIES = []  # lista de (numero, titulo, [(setup_sql,...)], select_sql_para_mostrar)

# --- 1: CREATE INDEX + agrupar por ciudad ---
QUERIES.append((
    1,
    "Crear indice idx_pacientes_ciudad y agrupar pacientes por ciudad",
    ["CREATE INDEX IF NOT EXISTS idx_pacientes_ciudad ON Pacientes(ciudad);"],
    """SELECT ciudad, COUNT(*) AS cantidad_pacientes
       FROM Pacientes
       GROUP BY ciudad
       ORDER BY cantidad_pacientes DESC""",
))

# --- 2: Vista con edad dinamica ---
QUERIES.append((
    2,
    "Crear vista vista_pacientes_info con edad calculada dinamicamente",
    ["""DROP VIEW IF EXISTS vista_pacientes_info;""",
     """CREATE VIEW vista_pacientes_info AS
        SELECT p.id_paciente, p.nombre, p.fecha_nacimiento,
               age_years(p.fecha_nacimiento) AS edad,
               s.descripcion AS sexo,
               p.numero, p.calle, p.ciudad
        FROM Pacientes p
        JOIN SexoBiologico s ON p.id_sexo = s.id_sexo;"""],
    "SELECT * FROM vista_pacientes_info ORDER BY edad LIMIT 15",
))

# --- 3: menores de edad ---
QUERIES.append((
    3, "Nombre y edad de pacientes menores de edad", [],
    "SELECT nombre, edad FROM vista_pacientes_info WHERE edad < 18 ORDER BY edad ASC",
))

# --- 4: UPDATE Luciana Gomez ---
QUERIES.append((
    4,
    "Actualizar la direccion de Luciana Gomez",
    ["""UPDATE Pacientes
        SET calle  = 'Calle Corrientes',
            numero = '500',
            ciudad = 'Buenos Aires'
        WHERE nombre = 'Luciana Gómez'
          AND calle  = 'Avenida Las Heras'
          AND numero = '121';"""],
    """SELECT id_paciente, nombre, calle, numero, ciudad
       FROM Pacientes WHERE nombre = 'Luciana Gómez'""",
))

# --- 5: medicos especialidad 4 ---
QUERIES.append((
    5, "Medicos cuya especialidad es id=4 (Dermatologia)", [],
    "SELECT nombre, matricula FROM Medicos WHERE especialidad_id = 4",
))

# --- 6: pacientes en BA ---
QUERIES.append((
    6, "Pacientes que viven en Buenos Aires (tolerante a inconsistencias)", [],
    """SELECT nombre,
              calle || ' ' || numero || ', ' || ciudad AS direccion
       FROM Pacientes
       WHERE LOWER(TRIM(ciudad)) IN ('buenos aires','bs aires','buenos aiers')""",
))

# --- 7: limpiar inconsistencias ---
QUERIES.append((
    7,
    "Corregir inconsistencias en los nombres de ciudades",
    ["""UPDATE Pacientes
        SET ciudad = INITCAP(REGEXP_REPLACE(TRIM(ciudad), '\\s+', ' '));""",
     """UPDATE Pacientes SET ciudad='Buenos Aires'
        WHERE ciudad IN ('Bs Aires','Buenos Aiers');""",
     """UPDATE Pacientes SET ciudad='Córdoba'
        WHERE ciudad IN ('Cordoba','Córodba');""",
     """UPDATE Pacientes SET ciudad='Mendoza' WHERE ciudad='Mendzoa';"""],
    "SELECT DISTINCT ciudad FROM Pacientes ORDER BY ciudad",
))

# --- 8: cantidad por ciudad (luego de la limpieza) ---
QUERIES.append((
    8, "Cantidad de pacientes por ciudad", [],
    """SELECT ciudad, COUNT(*) AS cantidad_pacientes
       FROM Pacientes
       GROUP BY ciudad
       ORDER BY cantidad_pacientes DESC, ciudad ASC""",
))

# --- 9: cantidad por sexo y ciudad ---
QUERIES.append((
    9, "Cantidad de pacientes por sexo en cada ciudad", [],
    """SELECT p.ciudad, s.descripcion AS sexo, COUNT(*) AS cantidad_pacientes
       FROM Pacientes p
       JOIN SexoBiologico s ON p.id_sexo = s.id_sexo
       GROUP BY p.ciudad, s.descripcion
       ORDER BY p.ciudad ASC, s.descripcion ASC""",
))

# --- 10: recetas por medico ---
QUERIES.append((
    10, "Cantidad de recetas emitidas por cada medico", [],
    """SELECT m.id_medico, m.nombre, COUNT(r.id_receta) AS total_recetas
       FROM Medicos m
       LEFT JOIN Recetas r ON m.id_medico = r.id_medico
       GROUP BY m.id_medico, m.nombre
       ORDER BY total_recetas DESC, m.nombre ASC""",
))

# --- 11: consultas medico 3 agosto 2024 ---
QUERIES.append((
    11, "Consultas del medico id=3 durante agosto de 2024", [],
    """SELECT c.id_consulta, c.fecha, c.id_paciente, p.nombre AS paciente,
              c.diagnostico, c.snomed_codigo
       FROM Consultas c
       JOIN Pacientes p ON c.id_paciente = p.id_paciente
       WHERE c.id_medico = 3
         AND c.fecha BETWEEN '2024-08-01' AND '2024-08-31'
       ORDER BY c.fecha ASC""",
))

# --- 12: pacientes y diagnosticos agosto 2024 ---
QUERIES.append((
    12, "Paciente, fecha y diagnostico de consultas en agosto 2024", [],
    """SELECT p.nombre AS paciente, c.fecha, c.diagnostico
       FROM Consultas c
       JOIN Pacientes p ON c.id_paciente = p.id_paciente
       WHERE c.fecha BETWEEN '2024-08-01' AND '2024-08-31'
       ORDER BY c.fecha ASC, p.nombre ASC""",
))

# --- 13: medicamentos recetados >1 vez por medico 2 ---
QUERIES.append((
    13, "Medicamentos recetados mas de una vez por el medico id=2", [],
    """SELECT med.nombre AS medicamento, COUNT(*) AS veces_recetado
       FROM Recetas r
       JOIN Medicamentos med ON r.id_medicamento = med.id_medicamento
       WHERE r.id_medico = 2
       GROUP BY med.id_medicamento, med.nombre
       HAVING COUNT(*) > 1
       ORDER BY veces_recetado DESC, med.nombre ASC""",
))

# --- 14: recetas totales por paciente ---
QUERIES.append((
    14, "Nombre de pacientes y cantidad total de recetas recibidas", [],
    """SELECT p.nombre AS paciente, COUNT(r.id_receta) AS total_recetas
       FROM Pacientes p
       LEFT JOIN Recetas r ON p.id_paciente = r.id_paciente
       GROUP BY p.id_paciente, p.nombre
       ORDER BY total_recetas DESC, p.nombre ASC""",
))

# --- 15: medicamento mas recetado ---
QUERIES.append((
    15, "Medicamento mas recetado y cantidad de recetas emitidas", [],
    """SELECT med.nombre AS medicamento, COUNT(*) AS cantidad_recetas
       FROM Recetas r
       JOIN Medicamentos med ON r.id_medicamento = med.id_medicamento
       GROUP BY med.id_medicamento, med.nombre
       ORDER BY cantidad_recetas DESC
       LIMIT 1""",
))

# --- 16: paciente, ultima consulta, diagnostico ---
QUERIES.append((
    16, "Paciente, fecha de su ultima consulta y diagnostico asociado", [],
    """SELECT p.nombre AS paciente, c.fecha AS ultima_consulta, c.diagnostico
       FROM Pacientes p
       JOIN Consultas c ON p.id_paciente = c.id_paciente
       WHERE c.fecha = (
           SELECT MAX(c2.fecha) FROM Consultas c2
            WHERE c2.id_paciente = p.id_paciente
       )
       ORDER BY p.nombre ASC""",
))

# --- 17: medico, paciente, total consultas ---
QUERIES.append((
    17, "Medico, paciente y total de consultas por par medico-paciente", [],
    """SELECT m.nombre AS medico, p.nombre AS paciente, COUNT(*) AS total_consultas
       FROM Consultas c
       JOIN Medicos m   ON c.id_medico   = m.id_medico
       JOIN Pacientes p ON c.id_paciente = p.id_paciente
       GROUP BY m.id_medico, m.nombre, p.id_paciente, p.nombre
       ORDER BY m.nombre ASC, p.nombre ASC""",
))

# --- 18: medicamento + total + medico + paciente ---
QUERIES.append((
    18, "Medicamento, total de recetas, medico y paciente (window function)", [],
    """SELECT med.nombre AS medicamento,
              COUNT(*) OVER (PARTITION BY med.id_medicamento) AS total_recetas_medicamento,
              m.nombre AS medico, p.nombre AS paciente, r.fecha
       FROM Recetas r
       JOIN Medicamentos med ON r.id_medicamento = med.id_medicamento
       JOIN Medicos       m  ON r.id_medico      = m.id_medico
       JOIN Pacientes     p  ON r.id_paciente    = p.id_paciente
       ORDER BY total_recetas_medicamento DESC,
                med.nombre, m.nombre, p.nombre""",
))

# --- 19: medico, total pacientes distintos ---
QUERIES.append((
    19, "Medico y total de pacientes distintos a los que ha atendido", [],
    """SELECT m.nombre AS medico, COUNT(DISTINCT c.id_paciente) AS total_pacientes
       FROM Medicos m
       LEFT JOIN Consultas c ON m.id_medico = c.id_medico
       GROUP BY m.id_medico, m.nombre
       ORDER BY total_pacientes DESC, m.nombre ASC""",
))

# --- 20: medico, total consultas a menores de edad ---
QUERIES.append((
    20, "Medico y consultas realizadas a pacientes menores de edad", [],
    """SELECT m.nombre AS medico, COUNT(*) AS consultas_menores
       FROM Consultas c
       JOIN Medicos   m ON c.id_medico   = m.id_medico
       JOIN Pacientes p ON c.id_paciente = p.id_paciente
       WHERE age_years(p.fecha_nacimiento) < 18
       GROUP BY m.id_medico, m.nombre
       ORDER BY consultas_menores DESC, m.nombre ASC""",
))

# ============================================================================
# Renderizado: dada una lista de columnas y filas, hacer una imagen PNG
# con aspecto de "tabla de SQL" (encabezado azul, alternancia de filas).
# ============================================================================
def render_table(num, titulo, columns, rows, info_extra=""):
    # Limite de filas mostradas para no generar PNGs absurdamente altos.
    MAX_ROWS = 30
    full_n   = len(rows)
    truncated = full_n > MAX_ROWS
    if truncated:
        rows = rows[:MAX_ROWS]
        info_extra = (info_extra + "  " if info_extra else "") + \
                     f"(mostrando {MAX_ROWS} de {full_n} filas)"
    n_rows = len(rows)

    # Anchura por columna segun el contenido
    col_max = []
    for i, c in enumerate(columns):
        m = len(str(c))
        for r in rows:
            v = "" if r[i] is None else str(r[i])
            if len(v) > m:
                m = len(v)
        col_max.append(min(m, 60))
    total_chars = max(28, sum(col_max) + 2 * len(columns))
    fig_w = max(8.5, min(18, total_chars * 0.105))

    # Reservamos espacio fijo para titulo arriba (en pulgadas)
    header_in = 0.95
    row_h_in  = 0.30
    body_in   = max(0.6, row_h_in * (max(n_rows, 1) + 1))   # +1 por encabezado
    fig_h     = header_in + body_in + 0.20                  # margen inferior

    fig, ax = plt.subplots(figsize=(fig_w, fig_h))
    ax.set_axis_off()

    # Titulo y subtitulo posicionados en pulgadas
    fig.text(0.02, 1 - 0.30 / fig_h, f"Consigna {num}: {titulo}",
             fontsize=12, fontweight="bold", ha="left", va="top",
             color="#1a2c4f")
    if info_extra:
        fig.text(0.02, 1 - 0.60 / fig_h, info_extra,
                 fontsize=9, color="#666", ha="left", va="top", style="italic")

    if n_rows == 0:
        ax.text(0.5, 0.5, "(sin filas devueltas)",
                ha="center", va="center", fontsize=11, color="#666",
                transform=ax.transAxes)
    else:
        def trunc(v):
            if v is None: return ""
            s = str(v)
            return s if len(s) <= 60 else s[:57] + "..."
        cell_text = [[trunc(v) for v in r] for r in rows]

        tbl = ax.table(cellText=cell_text,
                       colLabels=list(columns),
                       cellLoc="left",
                       colLoc="left",
                       loc="upper left",
                       bbox=[0, 0, 1, 1])
        tbl.auto_set_font_size(False)
        tbl.set_fontsize(9.5)

        for (row, col), cell in tbl.get_celld().items():
            cell.set_edgecolor("#bcbcbc")
            cell.set_linewidth(0.6)
            cell.PAD = 0.04
            if row == 0:
                cell.set_facecolor("#1a4ea3")
                cell.set_text_props(color="white", fontweight="bold")
            else:
                cell.set_facecolor("#f4f7fc" if row % 2 == 0 else "white")

    # ax ocupa solo la zona inferior, dejando header_in de margen arriba
    top_frac = 1 - header_in / fig_h
    plt.subplots_adjust(left=0.02, right=0.98, top=top_frac, bottom=0.02)

    out_path = os.path.join(OUT_DIR, f"{num:02d}_output.png")
    plt.savefig(out_path, dpi=140, facecolor="white")  # sin bbox_inches="tight"
    plt.close(fig)
    return out_path

# ============================================================================
# Ejecucion
# ============================================================================
def run_select(sql):
    cur = con.execute(sql)
    cols = [d[0] for d in cur.description] if cur.description else []
    rows = cur.fetchall()
    return cols, rows

for num, titulo, setup_stmts, select_sql in QUERIES:
    info = ""
    affected = None
    for stmt in setup_stmts:
        cur = con.execute(stmt)
        if cur.rowcount is not None and cur.rowcount > 0 and stmt.strip().upper().startswith("UPDATE"):
            affected = (affected or 0) + cur.rowcount
    con.commit()
    if affected is not None:
        info = f"({affected} fila/s afectada/s por UPDATE)"

    cols, rows = run_select(select_sql)
    path = render_table(num, titulo, cols, rows, info_extra=info)
    print(f"[OK] {num:02d} -> {os.path.basename(path)}  ({len(rows)} fila/s)")

print("Listo.")
