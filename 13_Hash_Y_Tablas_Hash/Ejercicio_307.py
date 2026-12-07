"""Ejercicio 307 — Hash Map con Compresión de Huffman.

Enunciado:
    Diseña una tabla de hash que comprima las claves mediante Huffman.

Solución:
    Entrenamos un código prefijo con frecuencias de bytes UTF-8.
    Empaquetamos los bits en bytes y guardamos su longitud para evitar
    ambigüedades por relleno. La tabla usa las claves comprimidas.
    Los bytes no presentes en el corpus reciben frecuencia inicial uno.
    La compresión no garantiza ahorro para claves cortas.
"""
from collections import Counter
from heapq import heapify, heappop, heappush
from itertools import count
from collections.abc import Iterable


class HashHuffman:
    def __init__(self, corpus: Iterable[str]) -> None:
        frecuencias = Counter({b: 1 for b in range(256)})
        for clave in corpus:
            frecuencias.update(clave.encode("utf-8"))
        orden = count()
        cola = [(f, next(orden), b) for b, f in frecuencias.items()]
        heapify(cola)
        while len(cola) > 1:
            f1, _, a = heappop(cola)
            f2, _, b = heappop(cola)
            heappush(cola, (f1 + f2, next(orden), (a, b)))
        self._codigos: dict[int, tuple[int, int]] = {}

        def recorrer(nodo, codigo: int, longitud: int) -> None:
            if isinstance(nodo, int):
                self._codigos[nodo] = codigo, longitud
            else:
                recorrer(nodo[0], codigo << 1, longitud + 1)
                recorrer(nodo[1], (codigo << 1) | 1, longitud + 1)

        recorrer(cola[0][2], 0, 0)
        self._tabla: dict[tuple[bytes, int], str] = {}

    def comprimir(self, clave: str) -> tuple[bytes, int]:
        salida = bytearray()
        acumulador = pendientes = longitud = 0
        for byte in clave.encode("utf-8"):
            codigo, bits = self._codigos[byte]
            acumulador = (acumulador << bits) | codigo
            pendientes += bits
            longitud += bits
            while pendientes >= 8:
                pendientes -= 8
                salida.append(acumulador >> pendientes)
                acumulador &= (1 << pendientes) - 1
        if pendientes:
            salida.append(acumulador << (8 - pendientes))
        return bytes(salida), longitud

    def insertar(self, clave: str, valor: str) -> None:
        self._tabla[self.comprimir(clave)] = valor

    def buscar(self, clave: str) -> str:
        return self._tabla[self.comprimir(clave)]

    def eliminar(self, clave: str) -> None:
        del self._tabla[self.comprimir(clave)]

    def __len__(self) -> int:
        return len(self._tabla)


if __name__ == '__main__':
    tabla = HashHuffman(["a" * 10000, "b" * 1000])
    claves = ["", "a", "aa", "ab", "á", "🐍", "a" * 100]
    for clave in claves:
        tabla.insertar(clave, clave)
    assert len(tabla) == len(claves)
    assert all(tabla.buscar(k) == k for k in claves)
    assert len({tabla.comprimir(k) for k in claves}) == len(claves)
    assert tabla.comprimir("a" * 100)[1] < 800
    tabla.insertar("a", "nuevo")
    assert tabla.buscar("a") == "nuevo"
    tabla.eliminar("a")
    try:
        tabla.buscar("a")
    except KeyError:
        pass
    else:
        raise AssertionError("Clave eliminada")
    print(tabla.comprimir("a" * 100))
