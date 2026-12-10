"""Ejercicio 327.

Enunciado:
    Calcula suma y promedio de una columna CSV.

Solución:
    Acumula Decimal y cuenta filas sin cargar el archivo.
"""
import csv
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

def estadisticas(ruta: Path, columna: str) -> tuple[Decimal,Decimal]:
    total=Decimal(0)
    n=0
    with ruta.open(encoding="utf-8",newline="") as f:
        for r in csv.DictReader(f):
            total+=Decimal(r[columna])
            n+=1
    if not n:
        raise ValueError("Sin datos")
    return total,total/n

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"datos.csv"
        p.write_text("valor\n2\n4\n",encoding="utf-8")
        assert estadisticas(p,"valor")== (6,3)
