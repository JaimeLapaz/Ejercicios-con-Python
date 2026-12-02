"""Ejercicio 297 — Colisiones de Cadena.

Enunciado:
    Crea una tabla de hash que maneje colisiones utilizando
    el método de cadenas (buckets).

Solución:
    Cada posición contiene una lista de pares clave-valor.
    Las claves que comparten índice se guardan en la misma lista.
    Buscar, insertar y eliminar recorren únicamente ese bucket:
    O(1) esperado con buena distribución y O(n) en el peor caso.
"""

from typing import Any


class TablaHashBuckets:
    def __init__(self, capacidad: int = 10) -> None:
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser positiva")
        self._buckets: list[list[tuple[str, Any]]] = [
            [] for _ in range(capacidad)
        ]
        self._cantidad = 0

    def _indice(self, clave: str) -> int:
        return sum(map(ord, clave)) % len(self._buckets)

    def __len__(self) -> int:
        return self._cantidad

    def insertar(self, clave: str, valor: Any) -> None:
        bucket = self._buckets[self._indice(clave)]
        for i, (actual, _) in enumerate(bucket):
            if actual == clave:
                bucket[i] = (clave, valor)
                return
        bucket.append((clave, valor))
        self._cantidad += 1

    def buscar(self, clave: str) -> Any:
        for actual, valor in self._buckets[self._indice(clave)]:
            if actual == clave:
                return valor
        raise KeyError(clave)

    def eliminar(self, clave: str) -> bool:
        bucket = self._buckets[self._indice(clave)]
        for i, (actual, _) in enumerate(bucket):
            if actual == clave:
                del bucket[i]
                self._cantidad -= 1
                return True
        return False

    def colisiones(self) -> int:
        """Cuenta las claves adicionales en buckets ocupados."""
        return sum(max(0, len(bucket) - 1) for bucket in self._buckets)


if __name__ == '__main__':
    tabla = TablaHashBuckets(3)
    tabla.insertar("a", 1)
    tabla.insertar("d", 2)
    tabla.insertar("g", None)
    assert len(tabla) == 3 and tabla.colisiones() == 2
    assert tabla.buscar("d") == 2 and tabla.buscar("g") is None
    tabla.insertar("d", 20)
    assert len(tabla) == 3 and tabla.buscar("d") == 20
    assert tabla.eliminar("a") and not tabla.eliminar("a")
    assert tabla.buscar("d") == 20 and tabla.colisiones() == 1
    try:
        tabla.buscar("a")
    except KeyError:
        pass
    else:
        raise AssertionError("La clave eliminada no debe existir")
    print(f"Claves: {len(tabla)}; colisiones: {tabla.colisiones()}")
