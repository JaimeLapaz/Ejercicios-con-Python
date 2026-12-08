"""Ejercicio 312.

Enunciado:
    Lee un archivo JSON y conviértelo en un diccionario Python.

Solución:
    Deserializamos el archivo con json.load y comprobamos que su
    elemento raíz sea un objeto JSON, equivalente a un diccionario.
"""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any


def leer_json(ruta: str | Path) -> dict[str, Any]:
    with open(ruta, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    if not isinstance(datos, dict):
        raise ValueError("El JSON debe contener un objeto en su raíz")
    return datos


if __name__ == '__main__':
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "datos.json"
        ruta.write_text('{"nombre": "Ana", "edad": 25, "activo": true}',
                        encoding="utf-8")
        datos = leer_json(ruta)
        assert datos == {"nombre": "Ana", "edad": 25, "activo": True}
        print(datos)
        ruta.write_text("{}", encoding="utf-8")
        assert leer_json(ruta) == {}
        ruta.write_text("[]", encoding="utf-8")
        try:
            leer_json(ruta)
        except ValueError:
            pass
        else:
            raise AssertionError("La raíz no es un objeto")
