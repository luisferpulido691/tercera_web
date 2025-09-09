# db_setup.py
import sqlite3

# Conexión y creación de tabla
conn = sqlite3.connect("formulario.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS mensajes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    telefono NUMBER NOT NULL
)
""")

conn.commit()
conn.close()