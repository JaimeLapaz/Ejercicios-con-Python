"""Ejercicio 303 — Estructura de Hash Compacta.

Enunciado:
    Diseña una estructura de hash compacta que optimice el uso de
    memoria para grandes conjuntos de datos.

Solución:
    Implementamos un conjunto de enteros de 64 bits mediante sondeo
    lineal. Un array almacena las claves sin objetos Python individuales
    y un mapa de bits indica las posiciones ocupadas. No necesitamos
    reservar un valor centinela. Redimensionamos al superar el 70 %.
    La búsqueda e inserción tienen coste esperado O(1) amortizado.
"""

from array import array
from sys import getsizeof


class HashCompacto:
    def __init__(self, capacidad: int = 8) -> None:
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser positiva")
        self._claves = array("q", [0]) * max(4, capacidad)
        self._ocupadas = bytearray((len(self._claves) + 7) // 8)
        self._cantidad = 0

    def __len__(self) -> int:
        return self._cantidad

    @staticmethod
    def _validar(clave: int) -> None:
        if not isinstance(clave, int):
            raise TypeError("La clave debe ser un entero")
        if not -(1 << 63) <= clave < (1 << 63):
            raise OverflowError("La clave debe caber en 64 bits con signo")

    def _ocupada(self, indice: int) -> bool:
        return bool(self._ocupadas[indice // 8] & (1 << (indice % 8)))

    def _marcar(self, indice: int) -> None:
        self._ocupadas[indice // 8] |= 1 << (indice % 8)

    def _localizar(self, clave: int) -> tuple[int, bool]:
        capacidad = len(self._claves)
        indice = hash(clave) % capacidad
        while self._ocupada(indice):
            if self._claves[indice] == clave:
                return indice, True
            indice = (indice + 1) % capacidad
        return indice, False

    def _redimensionar(self) -> None:
        claves, ocupadas = self._claves, self._ocupadas
        self._claves = array("q", [0]) * (2 * len(claves))
        self._ocupadas = bytearray((len(self._claves) + 7) // 8)
        for i, clave in enumerate(claves):
            if ocupadas[i // 8] & (1 << (i % 8)):
                indice, _ = self._localizar(clave)
                self._claves[indice] = clave
                self._marcar(indice)

    def insertar(self, clave: int) -> bool:
        """Devuelve True si la clave es nueva y False si ya existía."""
        self._validar(clave)
        indice, existe = self._localizar(clave)
        if existe:
            return False
        if (self._cantidad + 1) * 10 > len(self._claves) * 7:
            self._redimensionar()
            indice, _ = self._localizar(clave)
        self._claves[indice] = clave
        self._marcar(indice)
        self._cantidad += 1
        return True

    def buscar(self, clave: int) -> bool:
        self._validar(clave)
        return self._localizar(clave)[1]

    def __contains__(self, clave: int) -> bool:
        return self.buscar(clave)

    def memoria_bytes(self) -> int:
        """Tamaño de los dos contenedores internos, incluidos sus buffers."""
        return getsizeof(self._claves) + getsizeof(self._ocupadas)


if __name__ == '__main__':
    tabla = HashCompacto(8)
    # Estas claves colisionan inicialmente.
    for clave in (0, 8, 16, -1, -2):
        assert tabla.insertar(clave)
    assert not tabla.insertar(8)
    assert len(tabla) == 5
    assert all(clave in tabla for clave in (0, 8, 16, -1, -2))
    assert 24 not in tabla
    extremos = (-(1 << 63), (1 << 63) - 1)
    for clave in extremos:
        assert tabla.insertar(clave)
    assert all(clave in tabla for clave in extremos)

    grande = HashCompacto()
    for clave in range(10000):
        grande.insertar(clave)
    assert len(grande) == 10000
    assert all(clave in grande for clave in range(10000))
    assert 10000 not in grande
    try:
        grande.insertar(1 << 63)
    except OverflowError:
        pass
    else:
        raise AssertionError("La clave excede los 64 bits")

    referencia = set(range(10000))
    # Comparamos los contenedores, sin contar los objetos int del set.
    print(f"Hash compacto: {grande.memoria_bytes()} bytes")
    print(f"Set de Python: {getsizeof(referencia)} bytes")
