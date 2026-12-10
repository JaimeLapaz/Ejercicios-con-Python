"""Ejercicio 321.

Enunciado:
    Crea una tabla hash de empleados desde CSV.

Solución:
    Usa un diccionario indexado por ID único.
"""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

def empleados(ruta: Path) -> dict[str,dict[str,str]]:
    tabla={}
    with ruta.open(encoding="utf-8",newline="") as f:
        for fila in csv.DictReader(f):
            clave=fila["id"]
            if clave in tabla:
                raise ValueError("ID duplicado")
            tabla[clave]=fila
    return tabla

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"empleados.csv"
        p.write_text("id,nombre\n1,Ana\n",encoding="utf-8")
        assert empleados(p)["1"]["nombre"]=="Ana"
