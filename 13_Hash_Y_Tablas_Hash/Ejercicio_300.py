"""Ejercicio 300 — Tabla de Hash Distribuida.

Enunciado:
    Crea una tabla de hash distribuida que almacene datos en varios
    servidores y permita la recuperación eficiente de datos.

Solución:
    Simulamos servidores mediante diccionarios independientes. Usamos
    hashing consistente con nodos virtuales y búsqueda binaria en un
    anillo ordenado. Al cambiar los servidores, redistribuimos los datos.
    Es una simulación local, sin comunicación de red ni replicación.
"""

from bisect import bisect_left
from hashlib import sha256
from typing import Any


def hash_estable(texto: str) -> int:
    return int.from_bytes(sha256(texto.encode("utf-8")).digest(), "big")


class TablaHashDistribuida:
    def __init__(self, servidores: list[str], replicas: int = 64) -> None:
        if not servidores or len(set(servidores)) != len(servidores):
            raise ValueError("Se necesitan servidores únicos")
        if replicas <= 0:
            raise ValueError("El número de nodos virtuales debe ser positivo")
        self._replicas = replicas
        self._servidores: dict[str, dict[str, Any]] = {
            nombre: {} for nombre in servidores
        }
        self._reconstruir_anillo()

    def _reconstruir_anillo(self) -> None:
        self._anillo = sorted(
            (hash_estable(f"{nombre}:{i}"), nombre)
            for nombre in self._servidores
            for i in range(self._replicas)
        )
        self._posiciones = [posicion for posicion, _ in self._anillo]

    def servidor_de(self, clave: str) -> str:
        """Localiza el servidor en O(log V), con V nodos virtuales."""
        indice = bisect_left(self._posiciones, hash_estable(clave))
        return self._anillo[indice % len(self._anillo)][1]

    def insertar(self, clave: str, valor: Any) -> None:
        self._servidores[self.servidor_de(clave)][clave] = valor

    def buscar(self, clave: str) -> Any:
        """Devuelve el valor o lanza KeyError si no existe."""
        return self._servidores[self.servidor_de(clave)][clave]

    def eliminar(self, clave: str) -> None:
        del self._servidores[self.servidor_de(clave)][clave]

    def _redistribuir(self, nombres: list[str]) -> None:
        datos = [
            (clave, valor)
            for servidor in self._servidores.values()
            for clave, valor in servidor.items()
        ]
        self._servidores = {nombre: {} for nombre in nombres}
        self._reconstruir_anillo()
        for clave, valor in datos:
            self.insertar(clave, valor)

    def agregar_servidor(self, nombre: str) -> None:
        if nombre in self._servidores:
            raise ValueError("El servidor ya existe")
        self._redistribuir([*self._servidores, nombre])

    def quitar_servidor(self, nombre: str) -> None:
        if nombre not in self._servidores:
            raise KeyError(nombre)
        if len(self._servidores) == 1:
            raise ValueError("Debe quedar al menos un servidor")
        self._redistribuir([n for n in self._servidores if n != nombre])

    def distribucion(self) -> dict[str, int]:
        return {n: len(datos) for n, datos in self._servidores.items()}


if __name__ == "__main__":
    tabla = TablaHashDistribuida(["A", "B", "C"])
    for i in range(100):
        tabla.insertar(str(i), i)
    anteriores = {str(i): tabla.servidor_de(str(i)) for i in range(100)}
    tabla.agregar_servidor("D")
    for clave, servidor in anteriores.items():
        assert tabla.servidor_de(clave) in (servidor, "D")
        assert tabla.buscar(clave) == int(clave)
    tabla.quitar_servidor("B")
    assert all(tabla.buscar(str(i)) == i for i in range(100))
    tabla.insertar("0", None)
    assert tabla.buscar("0") is None
    tabla.eliminar("0")
    try:
        tabla.buscar("0")
    except KeyError:
        pass
    else:
        raise AssertionError("La clave debería estar eliminada")
    assert sum(tabla.distribucion().values()) == 99
    print(tabla.distribucion())
