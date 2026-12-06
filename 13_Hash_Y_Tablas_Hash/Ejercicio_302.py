"""Ejercicio 302 — Tabla de Hash Persistente.

Enunciado:
    Implementa una tabla de hash que permita versionar datos y consultar
    versiones anteriores.

Solución:
    Cada versión conserva una tupla de cubetas inmutables. Al modificar
    una clave, copiamos únicamente la cubeta afectada y la tupla exterior.
    Las demás cubetas se comparten entre versiones. Se pueden crear ramas
    desde versiones anteriores. La persistencia es estructural, en memoria,
    no almacenamiento en disco. Usamos claves y valores de tipo str para
    garantizar que los datos históricos no puedan mutar.
"""


class TablaHashPersistente:
    def __init__(self, capacidad: int = 16) -> None:
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser positiva")
        self._capacidad = capacidad
        self._versiones: list[tuple[tuple[tuple[str, str], ...], ...]] = [
            tuple(() for _ in range(capacidad))
        ]

    @property
    def ultima_version(self) -> int:
        return len(self._versiones) - 1

    def _tabla(self, version: int | None) -> tuple[tuple[tuple[str, str], ...], ...]:
        indice = self.ultima_version if version is None else version
        if not 0 <= indice < len(self._versiones):
            raise IndexError("Versión inexistente")
        return self._versiones[indice]

    def _indice(self, clave: str) -> int:
        if not isinstance(clave, str):
            raise TypeError("La clave debe ser una cadena")
        return hash(clave) % self._capacidad

    def _guardar(
        self,
        tabla: tuple[tuple[tuple[str, str], ...], ...],
        indice: int,
        cubeta: tuple[tuple[str, str], ...],
    ) -> int:
        nueva = tabla[:indice] + (cubeta,) + tabla[indice + 1:]
        self._versiones.append(nueva)
        return self.ultima_version

    def insertar(self, clave: str, valor: str, version: int | None = None) -> int:
        """Inserta o actualiza una clave y devuelve la nueva versión."""
        if not isinstance(valor, str):
            raise TypeError("El valor debe ser una cadena")
        tabla = self._tabla(version)
        indice = self._indice(clave)
        cubeta = tuple((k, v) for k, v in tabla[indice] if k != clave)
        return self._guardar(tabla, indice, cubeta + ((clave, valor),))

    def buscar(self, clave: str, version: int | None = None) -> str:
        """Consulta una versión sin modificarla."""
        tabla = self._tabla(version)
        for k, valor in tabla[self._indice(clave)]:
            if k == clave:
                return valor
        raise KeyError(clave)

    def eliminar(self, clave: str, version: int | None = None) -> int:
        """Elimina una clave en una nueva versión, conservando las anteriores."""
        tabla = self._tabla(version)
        indice = self._indice(clave)
        cubeta = tuple((k, v) for k, v in tabla[indice] if k != clave)
        if len(cubeta) == len(tabla[indice]):
            raise KeyError(clave)
        return self._guardar(tabla, indice, cubeta)

    def elementos(self, version: int | None = None) -> dict[str, str]:
        return dict(par for cubeta in self._tabla(version) for par in cubeta)


if __name__ == '__main__':
    # Una sola cubeta fuerza colisiones para comprobar el encadenamiento.
    tabla = TablaHashPersistente(1)
    v1 = tabla.insertar("a", "uno")
    v2 = tabla.insertar("b", "dos")
    v3 = tabla.insertar("a", "tres")
    v4 = tabla.eliminar("b")
    assert tabla.elementos(0) == {}
    assert tabla.elementos(v1) == {"a": "uno"}
    assert tabla.elementos(v2) == {"a": "uno", "b": "dos"}
    assert tabla.buscar("a", v3) == "tres"
    assert tabla.elementos(v4) == {"a": "tres"}
    v5 = tabla.insertar("c", "cuatro", version=v1)
    assert tabla.elementos(v5) == {"a": "uno", "c": "cuatro"}
    assert tabla.elementos(v4) == {"a": "tres"}
    try:
        tabla.buscar("b", v4)
    except KeyError:
        pass
    else:
        raise AssertionError("La clave debería estar eliminada")
    try:
        tabla.eliminar("inexistente")
    except KeyError:
        pass
    else:
        raise AssertionError("La clave no existe")
    assert tabla.ultima_version == v5
    try:
        tabla.elementos(-1)
    except IndexError:
        pass
    else:
        raise AssertionError("La versión negativa no es válida")
    for version in range(tabla.ultima_version + 1):
        print(f"Versión {version}: {tabla.elementos(version)}")
