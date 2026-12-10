"""Ejercicio 324.

Enunciado:
    Busca empleados con salario superior a un umbral.

Solución:
    Lee CSV con nombre y salario y compara Decimal.
"""
import csv
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

def buscar(ruta: Path, minimo: Decimal) -> list[dict[str,str]]:
    with ruta.open(encoding="utf-8",newline="") as f:
        return [r for r in csv.DictReader(f) if Decimal(r["salario"])>minimo]

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"empleados.csv"
        p.write_text("nombre,salario\nAna,2000\nLuis,1000\n",encoding="utf-8")
        assert [r["nombre"] for r in buscar(p,Decimal(1000))]==["Ana"]
