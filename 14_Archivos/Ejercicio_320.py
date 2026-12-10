"""Ejercicio 320.

Enunciado:
    Lee registros de estudiantes en objetos Estudiante.

Solución:
    Usa CSV con columnas nombre y nota y una dataclass.
"""
import csv
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

@dataclass
class Estudiante:
    nombre: str
    nota: float

def leer(ruta: Path) -> list[Estudiante]:
    with ruta.open(encoding="utf-8",newline="") as f:
        return [Estudiante(r["nombre"],float(r["nota"])) for r in csv.DictReader(f)]

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"alumnos.csv"
        p.write_text("nombre,nota\nAna,9\n",encoding="utf-8")
        assert leer(p)==[Estudiante("Ana",9)]
