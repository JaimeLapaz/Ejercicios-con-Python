"""Ejercicio 325.

Enunciado:
    Filtra ventas por fecha y guarda el resultado.

Solución:
    Lee CSV con fecha ISO y filtra un intervalo inclusivo.
"""
import csv
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

def filtrar(origen: Path, destino: Path, inicio: date, fin: date) -> int:
    if inicio>fin or origen.resolve()==destino.resolve():
        raise ValueError("Intervalo o destino inválido")
    cantidad=0
    with origen.open(encoding="utf-8",newline="") as f, destino.open("w",encoding="utf-8",newline="") as g:
        lector=csv.DictReader(f)
        if not lector.fieldnames or "fecha" not in lector.fieldnames:
            raise ValueError("Falta fecha")
        escritor=csv.DictWriter(g,fieldnames=lector.fieldnames)
        escritor.writeheader()
        for r in lector:
            if inicio<=date.fromisoformat(r["fecha"])<=fin:
                escritor.writerow(r)
                cantidad+=1
    return cantidad

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        a,b=Path(d)/"a.csv",Path(d)/"b.csv"
        a.write_text("fecha,total\n2026-01-01,10\n2026-02-01,20\n",encoding="utf-8")
        assert filtrar(a,b,date(2026,1,1),date(2026,1,31))==1
