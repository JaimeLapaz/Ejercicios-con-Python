"""Ejercicio 322.

Enunciado:
    Lee registros de ventas en una matriz.

Solución:
    Lee CSV numérico sin encabezado y valida dimensiones.
"""
import csv
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

def matriz(ruta: Path) -> list[list[Decimal]]:
    with ruta.open(encoding="utf-8",newline="") as f:
        filas=[[Decimal(v) for v in r] for r in csv.reader(f) if r]
    if filas and any(len(r)!=len(filas[0]) for r in filas):
        raise ValueError("Matriz irregular")
    return filas

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"ventas.csv"
        p.write_text("1,2\n3,4\n",encoding="utf-8")
        assert matriz(p)==[[1,2],[3,4]]
