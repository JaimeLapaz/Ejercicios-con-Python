"""Ejercicio 315.

Enunciado:
    Escribe un diccionario en un archivo JSON.

Solución:
    Serializamos con json.dumps antes de abrir el archivo para evitar
    truncarlo si los datos no son serializables. Conservamos Unicode.
"""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any


def escribir_json(ruta: str | Path, datos: dict[str, Any]) -> None:
    texto = json.dumps(datos, ensure_ascii=False, indent=4, allow_nan=False)
    Path(ruta).write_text(texto + "\n", encoding="utf-8")


if __name__ == '__main__':
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "datos.json"
        datos = {"nombre": "José", "activo": True, "notas": [8, 9]}
        escribir_json(ruta, datos)
        assert json.loads(ruta.read_text(encoding="utf-8")) == datos
        print(ruta.read_text(encoding="utf-8"))
        escribir_json(ruta, {})
        assert json.loads(ruta.read_text(encoding="utf-8")) == {}
