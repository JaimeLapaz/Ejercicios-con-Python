"""Ejercicio 329.

Enunciado:
    Calcula ventas totales por producto.

Solución:
    Acumula importes Decimal por producto en un diccionario.
"""
import csv
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

def totales(ruta: Path) -> dict[str,Decimal]:
    resultado={}
    with ruta.open(encoding="utf-8",newline="") as f:
        for r in csv.DictReader(f):
            p=r["producto"]
            resultado[p]=resultado.get(p,Decimal(0))+Decimal(r["total"])
    return resultado

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"ventas.csv"
        p.write_text("producto,total\nA,2.5\nA,3.5\nB,1\n",encoding="utf-8")
        assert totales(p)=={"A":6,"B":1}
