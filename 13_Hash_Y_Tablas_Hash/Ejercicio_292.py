"""Ejercicio 292 — Contar Colisiones.

Enunciado:
    Desarrolla una función que cuente el número de colisiones
    en una tabla de hash.

Solución:
    Contar las inserciones de claves distintas que encuentran una
    cubeta ocupada. Una cubeta con n claves aporta n - 1 colisiones.
    No se cuentan las actualizaciones ni los pares de claves.
"""

from collections.abc import Iterable
from Ejercicio_288 import hash_simple


def contar_colisiones(claves: Iterable[str], capacidad: int) -> int:
    if capacidad <= 0:
        raise ValueError("La capacidad debe ser positiva")
    cubetas: list[set[str]] = [set() for _ in range(capacidad)]
    colisiones = 0
    for clave in claves:
        cubeta = cubetas[hash_simple(clave) % capacidad]
        if clave in cubeta:
            continue
        if cubeta:
            colisiones += 1
        cubeta.add(clave)
    return colisiones


if __name__ == '__main__':
    assert contar_colisiones(["ab", "ba", "ab"], 10) == 1
    assert contar_colisiones(["a", "b", "c"], 10) == 0
    assert contar_colisiones(["a", "b", "c"], 1) == 2
    assert contar_colisiones([], 5) == 0
    print(contar_colisiones(["ab", "ba", "c"], 5))
