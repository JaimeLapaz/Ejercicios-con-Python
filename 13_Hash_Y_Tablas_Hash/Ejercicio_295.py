"""Ejercicio 295 — Carga de la Tabla.

Enunciado:
    Diseña una función que calcule el factor de carga de una tabla
    de hash y la redimensione si es necesario.

Solución:
    El factor de carga es el número de claves distintas dividido
    por la capacidad. Si supera el umbral, ampliar la tabla y volver
    a calcular el índice de cada clave. Reutilizar la tabla enlazada
    del ejercicio 294. El redimensionamiento cuesta O(n + m), donde
    n es el número de claves y m la nueva capacidad.
"""

from math import ceil, isfinite
from typing import Any

from Ejercicio_294 import TablaHash


def factor_carga(tabla: TablaHash) -> float:
    return len(tabla) / tabla.capacidad


def redimensionar_si_necesario(
    tabla: TablaHash, umbral: float = 0.75
) -> TablaHash:
    """Devuelve la tabla original o una nueva con todos sus elementos."""
    if not isfinite(umbral) or not 0 < umbral <= 1:
        raise ValueError("El umbral debe estar entre 0 y 1")
    if factor_carga(tabla) <= umbral:
        return tabla
    capacidad = max(tabla.capacidad * 2, ceil(len(tabla) / umbral))
    nueva = TablaHash(capacidad)
    for clave, valor in tabla.elementos():
        nueva.insertar(clave, valor)
    return nueva


class TablaHashDinamica:
    def __init__(self, capacidad: int = 4, umbral: float = 0.75) -> None:
        self._tabla = redimensionar_si_necesario(TablaHash(capacidad), umbral)
        self._umbral = umbral

    @property
    def capacidad(self) -> int:
        return self._tabla.capacidad

    @property
    def carga(self) -> float:
        return factor_carga(self._tabla)

    def __len__(self) -> int:
        return len(self._tabla)

    def insertar(self, clave: str, valor: Any) -> None:
        self._tabla.insertar(clave, valor)
        self._tabla = redimensionar_si_necesario(self._tabla, self._umbral)

    def buscar(self, clave: str) -> Any:
        return self._tabla.buscar(clave)

    def eliminar(self, clave: str) -> bool:
        return self._tabla.eliminar(clave)


if __name__ == '__main__':
    tabla = TablaHashDinamica()
    for i in range(3):
        tabla.insertar(str(i), i)
    assert tabla.capacidad == 4 and tabla.carga == 0.75
    tabla.insertar("3", 3)
    assert tabla.capacidad == 8 and tabla.carga == 0.5
    tabla.insertar("0", 100)
    assert len(tabla) == 4 and tabla.buscar("0") == 100
    assert tabla.buscar("3") == 3
    for i in range(4, 50):
        tabla.insertar(str(i), i)
        assert tabla.carga <= 0.75
    assert all(tabla.buscar(str(i)) == i for i in range(1, 50))
    assert tabla.eliminar("0") and len(tabla) == 49
    pequeña = TablaHashDinamica(1, 0.1)
    pequeña.insertar("x", None)
    assert pequeña.carga <= 0.1 and pequeña.buscar("x") is None
    print(f"Capacidad: {tabla.capacidad}; carga: {tabla.carga:.2f}")
