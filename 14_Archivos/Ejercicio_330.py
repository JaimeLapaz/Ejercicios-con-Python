"""Ejercicio 330.

Enunciado:
    Convierte registros de empleados a JSON.

Solución:
    Lee CSV y serializa una lista de objetos JSON.
"""
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory

def convertir(origen: Path, destino: Path) -> None:
    with origen.open(encoding="utf-8",newline="") as f:
        datos=list(csv.DictReader(f))
    destino.write_text(json.dumps(datos,ensure_ascii=False,indent=2),encoding="utf-8")

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        a,b=Path(d)/"a.csv",Path(d)/"b.json"
        a.write_text("id,nombre\n1,Ana\n",encoding="utf-8")
        convertir(a,b)
        assert json.loads(b.read_text(encoding="utf-8"))==[{"id":"1","nombre":"Ana"}]
