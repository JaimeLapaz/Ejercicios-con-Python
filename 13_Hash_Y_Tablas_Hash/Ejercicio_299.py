"""Ejercicio 299 — Tabla de Hash Abierta.

Enunciado:
    Diseña una tabla de hash abierta que maneje colisiones mediante
    el uso de sondas y resuelva colisiones de manera eficiente.

Solución:
    Usamos direccionamiento abierto con sondeo lineal circular.
    Una marca de borrado conserva las cadenas de búsqueda.
    Redimensionamos al superar el 70 % de ocupación (incluidos borrados).
    Las operaciones son O(1) amortizado esperado con buena distribución
    y O(n) en el peor caso.
"""

from typing import Any

_BORRADO = object()


class TablaHashAbierta:
    def __init__(self, capacidad: int = 8) -> None:
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser positiva")
        self._celdas: list[Any] = [None] * max(4, capacidad)
        self._cantidad = 0
        self._ocupadas = 0

    def __len__(self) -> int:
        return self._cantidad

    def _localizar(self, clave: str) -> tuple[int, bool]:
        capacidad = len(self._celdas)
        inicio = hash(clave) % capacidad
        borrado = None
        for paso in range(capacidad):
            indice = (inicio + paso) % capacidad
            celda = self._celdas[indice]
            if celda is None:
                return (indice if borrado is None else borrado), False
            if celda is _BORRADO:
                if borrado is None:
                    borrado = indice
            elif celda[0] == clave:
                return indice, True
        if borrado is not None:
            return borrado, False
        raise RuntimeError("Tabla llena")

    def _redimensionar(self) -> None:
        anteriores = self._celdas
        self._celdas = [None] * (2 * len(anteriores))
        self._cantidad = self._ocupadas = 0
        for celda in anteriores:
            if celda is not None and celda is not _BORRADO:
                self.insertar(*celda)

    def insertar(self, clave: str, valor: Any) -> None:
        indice, existe = self._localizar(clave)
        if existe:
            self._celdas[indice] = (clave, valor)
            return
        if (self._ocupadas + 1) * 10 > len(self._celdas) * 7:
            self._redimensionar()
            indice, _ = self._localizar(clave)
        if self._celdas[indice] is None:
            self._ocupadas += 1
        self._celdas[indice] = (clave, valor)
        self._cantidad += 1

    def buscar(self, clave: str) -> Any:
        indice, existe = self._localizar(clave)
        if not existe:
            raise KeyError(clave)
        return self._celdas[indice][1]

    def eliminar(self, clave: str) -> bool:
        indice, existe = self._localizar(clave)
        if not existe:
            return False
        self._celdas[indice] = _BORRADO
        self._cantidad -= 1
        return True


if __name__ == '__main__':
    tabla = TablaHashAbierta(4)
    # Cinco claves garantizan alguna colisión entre cuatro índices.
    grupos: dict[int, str] = {}
    for i in range(5):
        clave = str(i)
        indice = hash(clave) % 4
        if indice in grupos:
            primera, segunda = grupos[indice], clave
            break
        grupos[indice] = clave
    tabla.insertar(primera, 1)
    tabla.insertar(segunda, None)
    assert tabla.eliminar(primera)
    assert tabla.buscar(segunda) is None
    tabla.insertar(segunda, 2)
    assert len(tabla) == 1
    tabla.insertar(primera, 3)
    assert len(tabla) == 2
    for i in range(100):
        tabla.insertar(f"clave{i}", i)
    assert len(tabla) == 102
    assert tabla.buscar(primera) == 3 and tabla.buscar(segunda) == 2
    assert all(tabla.buscar(f"clave{i}") == i for i in range(100))
    assert not tabla.eliminar("ausente")
    try:
        tabla.buscar("ausente")
    except KeyError:
        pass
    else:
        raise AssertionError("La clave no debe existir")
    print(f"Pruebas correctas: {len(tabla)} claves.")
