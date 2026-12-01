"""Ejercicio 293 — Función de Hash Mejorada.

Enunciado:
    Mejora la función de hash utilizando técnicas como el método de
    división o multiplicación y evalúa su rendimiento.

Solución:
    Usar un hash polinómico con base 31 y reducción modular en cada
    paso. Comparar distribución, colisiones y tiempo con la suma
    de códigos de caracteres. No es un hash criptográfico.
"""

from collections.abc import Callable, Iterable
from time import perf_counter


def hash_simple(clave: str, capacidad: int) -> int:
    if capacidad <= 0:
        raise ValueError("La capacidad debe ser positiva")
    return sum(map(ord, clave)) % capacidad


def hash_mejorado(clave: str, capacidad: int) -> int:
    if capacidad <= 0:
        raise ValueError("La capacidad debe ser positiva")
    resultado = 0
    for caracter in clave:
        resultado = (31 * resultado + ord(caracter)) % capacidad
    return resultado


def evaluar_hash(
    funcion: Callable[[str, int], int],
    claves: Iterable[str],
    capacidad: int,
) -> tuple[int, int, float]:
    """Devuelve cubetas ocupadas, colisiones y segundos de cálculo."""
    if capacidad <= 0:
        raise ValueError("La capacidad debe ser positiva")
    distintas = list(dict.fromkeys(claves))
    inicio = perf_counter()
    indices = [funcion(clave, capacidad) for clave in distintas]
    segundos = perf_counter() - inicio
    ocupadas = len(set(indices))
    return ocupadas, len(distintas) - ocupadas, segundos


if __name__ == '__main__':
    claves = ["abc", "acb", "bac", "bca", "cab", "cba"]
    assert hash_simple("ab", 101) == hash_simple("ba", 101)
    assert hash_mejorado("ab", 101) != hash_mejorado("ba", 101)
    assert evaluar_hash(hash_simple, claves, 101)[1] == 5
    assert evaluar_hash(hash_mejorado, claves, 101)[1] < 5
    assert evaluar_hash(hash_mejorado, [], 101)[:2] == (0, 0)
    assert 0 <= hash_mejorado("España", 101) < 101
    for funcion in (hash_simple, hash_mejorado):
        ocupadas, colisiones, segundos = evaluar_hash(funcion, claves, 101)
        print(f"{funcion.__name__}: {ocupadas} cubetas, "
              f"{colisiones} colisiones, {segundos:.8f} s")
