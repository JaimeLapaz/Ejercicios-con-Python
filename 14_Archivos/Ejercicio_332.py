"""Ejercicio 332.

Enunciado:
    Convierte JSON a CSV.

Solución:
    Une encabezados de objetos y serializa campos anidados.
"""
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory

def convertir(origen: Path, destino: Path) -> None:
    datos=json.loads(origen.read_text(encoding="utf-8"))
    if not isinstance(datos,list) or any(not isinstance(r,dict) for r in datos):
        raise ValueError("Se requiere una lista de objetos")
    campos=list(dict.fromkeys(k for r in datos for k in r))
    with destino.open("w",encoding="utf-8",newline="") as f:
        if campos:
            escritor=csv.DictWriter(f,fieldnames=campos)
            escritor.writeheader()
            for r in datos:
                escritor.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in r.items()})

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        a,b=Path(d)/"a.json",Path(d)/"b.csv"
        a.write_text('[{"nombre":"Ana"},{"edad":20}]',encoding="utf-8")
        convertir(a,b)
        assert b.read_text(encoding="utf-8").splitlines()==["nombre,edad","Ana,",",20"]
