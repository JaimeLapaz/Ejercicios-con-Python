"""Ejercicio 296 — Eliminar Colisiones.

Enunciado:
    Desarrolla un algoritmo para reducir o eliminar colisiones
    en una tabla de hash.

Solución:
    Probar capacidades crecientes con un hash polinómico y conservar la
    mejor distribución encontrada. No se garantiza eliminar todas
    las colisiones con una búsqueda de capacidad limitada.
"""

from typing import Iterable


def indice_hash(clave: str, capacidad: int) -> int:
    if capacidad <= 0:
        raise ValueError("La capacidad debe ser positiva")
    resultado = 0
    for caracter in clave:
        resultado = (31 * resultado + ord(caracter)) % capacidad
    return resultado


def contar_colisiones(claves: Iterable[str], capacidad: int) -> int:
    if capacidad <= 0:
        raise ValueError("La capacidad debe ser positiva")
    unicas = set(claves)
    return len(unicas) - len({indice_hash(c, capacidad) for c in unicas})


def reducir_colisiones(
    claves: Iterable[str], capacidad: int, intentos: int = 100
) -> tuple[int, int]:
    """Devuelve la mejor capacidad y su número de colisiones."""
    if capacidad <= 0 or intentos <= 0:
        raise ValueError("Capacidad e intentos deben ser positivos")
    unicas = set(claves)
    mejor = capacidad
    minimo = contar_colisiones(unicas, capacidad)
    for candidata in range(capacidad + 1, capacidad + intentos):
        if minimo == 0:
            break
        colisiones = contar_colisiones(unicas, candidata)
        if colisiones < minimo:
            mejor, minimo = candidata, colisiones
    return mejor, minimo


if __name__ == '__main__':
    claves = ["a", "d", "g", "a"]
    assert contar_colisiones(claves, 3) == 2
    capacidad, colisiones = reducir_colisiones(claves, 3)
    assert capacidad == 4 and colisiones == 0
    assert reducir_colisiones([], 2) == (2, 0)
    # Estas dos cadenas tienen el mismo hash polinómico incluso
    # antes de aplicar el módulo: aumentar la capacidad no basta.
    assert reducir_colisiones(["Aa", "BB"], 3)[1] == 1
    print(f"Capacidad: {capacidad}; colisiones: {colisiones}")
