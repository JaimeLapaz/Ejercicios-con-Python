"""Ejercicio 294 — Tabla de Hash con Resolución de Colisiones.

Enunciado:
    Implementa una tabla de hash que maneje colisiones utilizando
    listas enlazadas.

Solución:
    Cada cubeta contiene la cabeza de una lista simplemente enlazada.
    Las claves que comparten índice se guardan en nodos independientes.
    La búsqueda cuesta O(k) para una cadena de k nodos.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from Ejercicio_293 import hash_mejorado


@dataclass
class Nodo:
    clave: str
    valor: Any
    siguiente: Nodo | None = None


class TablaHash:
    def __init__(self, capacidad: int = 11) -> None:
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser positiva")
        self._cubetas: list[Nodo | None] = [None] * capacidad
        self._cantidad = 0

    @property
    def capacidad(self) -> int:
        return len(self._cubetas)

    def __len__(self) -> int:
        return self._cantidad

    def _indice(self, clave: str) -> int:
        return hash_mejorado(clave, self.capacidad)

    def insertar(self, clave: str, valor: Any) -> None:
        indice = self._indice(clave)
        nodo = self._cubetas[indice]
        while nodo is not None:
            if nodo.clave == clave:
                nodo.valor = valor
                return
            nodo = nodo.siguiente
        self._cubetas[indice] = Nodo(clave, valor, self._cubetas[indice])
        self._cantidad += 1

    def buscar(self, clave: str) -> Any:
        nodo = self._cubetas[self._indice(clave)]
        while nodo is not None:
            if nodo.clave == clave:
                return nodo.valor
            nodo = nodo.siguiente
        raise KeyError(clave)

    def eliminar(self, clave: str) -> bool:
        indice = self._indice(clave)
        anterior = None
        nodo = self._cubetas[indice]
        while nodo is not None:
            if nodo.clave == clave:
                if anterior is None:
                    self._cubetas[indice] = nodo.siguiente
                else:
                    anterior.siguiente = nodo.siguiente
                self._cantidad -= 1
                return True
            anterior, nodo = nodo, nodo.siguiente
        return False

    def elementos(self) -> list[tuple[str, Any]]:
        resultado = []
        for nodo in self._cubetas:
            while nodo is not None:
                resultado.append((nodo.clave, nodo.valor))
                nodo = nodo.siguiente
        return resultado


if __name__ == '__main__':
    tabla = TablaHash(1)  # Fuerza todas las colisiones.
    tabla.insertar("a", 1)
    tabla.insertar("b", None)
    tabla.insertar("c", 3)
    tabla.insertar("a", 10)
    assert len(tabla) == 3
    assert tabla.buscar("a") == 10
    assert tabla.buscar("b") is None
    assert tabla.eliminar("b")  # Nodo intermedio.
    assert tabla.eliminar("c")  # Cabeza.
    assert not tabla.eliminar("x")
    assert tabla.elementos() == [("a", 10)]
    assert tabla.eliminar("a")
    assert len(tabla) == 0
    try:
        tabla.buscar("a")
    except KeyError:
        pass
    else:
        raise AssertionError("La clave eliminada no debe existir")
    print("Pruebas de listas enlazadas superadas.")
