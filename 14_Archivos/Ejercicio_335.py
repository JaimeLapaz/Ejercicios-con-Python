"""Ejercicio 335.

Enunciado:
    Realiza consultas SQL en SQLite.

Solución:
    Abre SQLite en modo solo lectura y admite parámetros SQL.
"""
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import closing
from typing import Any

def consultar(ruta: Path, sql: str, parametros: tuple=()) -> list[tuple[Any,...]]:
    with closing(sqlite3.connect(ruta.resolve().as_uri()+"?mode=ro",uri=True)) as conexion:
        conexion.execute("PRAGMA query_only=ON")
        return conexion.execute(sql,parametros).fetchall()

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"datos.db"
        with closing(sqlite3.connect(p)) as c:
            c.execute("CREATE TABLE alumnos(nombre TEXT, nota INTEGER)")
            c.execute("INSERT INTO alumnos VALUES (?,?)",("Ana",9))
            c.commit()
        assert consultar(p,"SELECT nombre FROM alumnos WHERE nota > ?",(8,))==[("Ana",)]
