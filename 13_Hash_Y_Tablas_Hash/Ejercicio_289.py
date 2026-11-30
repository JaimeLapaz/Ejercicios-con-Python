"""Ejercicio 289 — Tabla de Hash.

Enunciado:
    Crea una tabla de hash que permita agregar pares clave-valor
    y recuperar valores por clave.

Solución:
    Usar un arreglo de cubetas e indexarlo mediante el hash de la clave.
    Cada cubeta guarda pares para distinguir claves que comparten índice.
"""


class TablaHash:
    def __init__(self, capacidad: int = 10) -> None:
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser positiva")
        self._cubetas: list[list[tuple[str, object]]] = [
            [] for _ in range(capacidad)
        ]

    def _indice(self, clave: str) -> int:
        return sum(map(ord, clave)) % len(self._cubetas)

    def agregar(self, clave: str, valor: object) -> None:
        cubeta = self._cubetas[self._indice(clave)]
        for i, (existente, _) in enumerate(cubeta):
            if existente == clave:
                cubeta[i] = (clave, valor)
                return
        cubeta.append((clave, valor))

    def recuperar(self, clave: str) -> object:
        for existente, valor in self._cubetas[self._indice(clave)]:
            if existente == clave:
                return valor
        raise KeyError(clave)


if __name__ == '__main__':
    tabla = TablaHash()
    tabla.agregar("ab", 10)
    tabla.agregar("ba", 20)
    tabla.agregar("ab", 30)
    assert tabla.recuperar("ab") == 30
    assert tabla.recuperar("ba") == 20
    tabla.agregar("nulo", None)
    assert tabla.recuperar("nulo") is None
    try:
        tabla.recuperar("ausente")
    except KeyError:
        pass
    else:
        raise AssertionError("Se esperaba KeyError")
    print(tabla.recuperar("ab"))
