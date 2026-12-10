"""Ejercicio 337.

Enunciado:
    Procesa registros IoT en tiempo real en una base NoSQL.

Solución:
    Sigue un archivo JSON Lines en crecimiento y almacena registros en dbm, una base clave-valor local; sensor y fecha identifican cada registro.
"""
import json
import dbm
import time
from pathlib import Path
from tempfile import TemporaryDirectory
from collections.abc import Iterable
from typing import Any

def procesar(lineas: Iterable[str], ruta: Path) -> int:
    cantidad=0
    with dbm.open(str(ruta),"c") as db:
        for linea in lineas:
            if not linea.strip():
                continue
            dato=json.loads(linea)
            if not isinstance(dato,dict) or not all(k in dato for k in ("sensor","fecha","valor")):
                raise ValueError("Registro inválido")
            clave=json.dumps([dato["sensor"],dato["fecha"]],ensure_ascii=False).encode()
            db[clave]=json.dumps(dato,ensure_ascii=False).encode()
            cantidad+=1
    return cantidad

def seguir(ruta: Path, espera: float=0.2) -> Iterable[str]:
    if espera<=0:
        raise ValueError("Espera inválida")
    with ruta.open(encoding="utf-8") as f:
        while True:
            posicion=f.tell()
            linea=f.readline()
            if linea.endswith("\n"):
                yield linea
            else:
                f.seek(posicion)
                time.sleep(espera)

def consultar(ruta: Path, sensor: str, fecha: str) -> dict[str,Any]:
    with dbm.open(str(ruta),"r") as db:
        return json.loads(db[json.dumps([sensor,fecha],ensure_ascii=False).encode()])

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"sensores"
        assert procesar(['{"sensor":"s1","fecha":"2026-01-01","valor":23}'],p)==1
        assert consultar(p,"s1","2026-01-01")["valor"]==23
