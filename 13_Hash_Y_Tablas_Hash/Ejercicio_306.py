"""Ejercicio 306 — Hashing de Datos Grandes.

Enunciado:
    Desarrolla un algoritmo de hashing para datos que no caben en memoria.

Solución:
    Calculamos SHA-256 incrementalmente leyendo bloques binarios.
    La memoria auxiliar depende del tamaño del bloque, no del archivo.
"""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import BinaryIO


def hash_flujo(flujo: BinaryIO, bloque: int = 1024 * 1024) -> str:
    if bloque <= 0:
        raise ValueError("El tamaño del bloque debe ser positivo")
    resumen = sha256()
    while datos := flujo.read(bloque):
        resumen.update(datos)
    return resumen.hexdigest()


def hash_archivo(ruta: str | Path, bloque: int = 1024 * 1024) -> str:
    with open(ruta, "rb") as archivo:
        return hash_flujo(archivo, bloque)


if __name__ == '__main__':
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "datos.bin"
        datos = bytes(range(256)) * 100
        ruta.write_bytes(datos)
        esperado = sha256(datos).hexdigest()
        for bloque in (1, 127, 4096, 65536):
            assert hash_archivo(ruta, bloque) == esperado
        print(esperado)
        ruta.write_bytes(b"")
        assert hash_archivo(ruta) == sha256(b"").hexdigest()
        try:
            hash_archivo(ruta, 0)
        except ValueError:
            pass
        else:
            raise AssertionError("Bloque inválido")
