"""Ejercicio 328.

Enunciado:
    Encuentra mínimo y máximo y sus ubicaciones.

Solución:
    Lee un número por línea y conserva la primera ubicación de cada extremo.
"""
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

def extremos(ruta: Path) -> tuple[tuple[Decimal,int],tuple[Decimal,int]]:
    menor=mayor=None
    with ruta.open(encoding="utf-8") as f:
        for i,linea in enumerate(f,1):
            if not linea.strip():
                continue
            v=Decimal(linea.strip())
            if not v.is_finite():
                raise ValueError("Número no finito")
            if menor is None or v<menor[0]:
                menor=(v,i)
            if mayor is None or v>mayor[0]:
                mayor=(v,i)
    if menor is None or mayor is None:
        raise ValueError("Sin datos")
    return menor,mayor

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"datos"
        p.write_text("4\n1\n9\n",encoding="utf-8")
        assert extremos(p)==((1,2),(9,3))
