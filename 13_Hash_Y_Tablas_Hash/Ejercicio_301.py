"""Ejercicio 301 — Hash Map de Frecuencia.

Enunciado:
    Desarrolla una tabla de hash que cuente la frecuencia de elementos
    en una lista o conjunto de datos.

Solución:
    Implementamos una tabla con encadenamiento y redimensionamiento.
    Cada entrada guarda un elemento y su contador. Admitimos elementos
    hashables y procesamos iterables sin copiarlos. El coste esperado
    es O(n) para contar n elementos, con O(k) espacio para k distintos.
"""

from collections.abc import Hashable, Iterable


class HashMapFrecuencia:
    def __init__(self, capacidad: int = 8) -> None:
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser positiva")
        self._cubetas: list[list[tuple[Hashable, int]]] = [
            [] for _ in range(capacidad)
        ]
        self._distintos = 0

    def _cubeta(self, elemento: Hashable) -> list[tuple[Hashable, int]]:
        return self._cubetas[hash(elemento) % len(self._cubetas)]

    def __len__(self) -> int:
        return self._distintos

    def agregar(self, elemento: Hashable) -> None:
        cubeta = self._cubeta(elemento)
        for i, (clave, cantidad) in enumerate(cubeta):
            if clave is elemento or clave == elemento:
                cubeta[i] = (clave, cantidad + 1)
                return
        cubeta.append((elemento, 1))
        self._distintos += 1
        if self._distintos / len(self._cubetas) > 0.75:
            self._redimensionar()

    def _redimensionar(self) -> None:
        anteriores = self._cubetas
        self._cubetas = [[] for _ in range(2 * len(anteriores))]
        for cubeta in anteriores:
            for clave, cantidad in cubeta:
                self._cubeta(clave).append((clave, cantidad))

    def actualizar(self, elementos: Iterable[Hashable]) -> None:
        for elemento in elementos:
            self.agregar(elemento)

    def frecuencia(self, elemento: Hashable) -> int:
        for clave, cantidad in self._cubeta(elemento):
            if clave is elemento or clave == elemento:
                return cantidad
        return 0

    def frecuencias(self) -> dict[Hashable, int]:
        return {
            clave: cantidad
            for cubeta in self._cubetas
            for clave, cantidad in cubeta
        }


def contar_frecuencias(elementos: Iterable[Hashable]) -> dict[Hashable, int]:
    tabla = HashMapFrecuencia()
    tabla.actualizar(elementos)
    return tabla.frecuencias()


if __name__ == "__main__":
    assert contar_frecuencias([1, 2, 1, 3, 2, 1]) == {1: 3, 2: 2, 3: 1}
    assert contar_frecuencias([]) == {}
    assert contar_frecuencias({"a", "b"}) == {"a": 1, "b": 1}
    tabla = HashMapFrecuencia(4)
    # 0 y 4 colisionan inicialmente, pero conservan sus contadores.
    tabla.actualizar([0, 4, 0])
    assert tabla.frecuencia(0) == 2
    assert tabla.frecuencia(4) == 1
    tabla.actualizar(range(100))
    assert len(tabla) == 100
    assert tabla.frecuencia(0) == 3
    assert tabla.frecuencia(4) == 2
    assert tabla.frecuencia(-1) == 0
    assert contar_frecuencias(x for x in "banana") == {
        "b": 1, "a": 3, "n": 2
    }
    print(contar_frecuencias("banana"))
