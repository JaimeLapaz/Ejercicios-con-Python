"""Ejercicio 305 — Tabla de Hash Inmutable.

Enunciado:
    Implementa una tabla de hash que no pueda modificarse una vez creada.

Solución:
    Construimos cubetas de tuplas mediante encadenamiento y congelamos
    la instancia. Las claves y valores son cadenas inmutables.
"""
from dataclasses import dataclass
from collections.abc import Iterable


@dataclass(frozen=True, slots=True, init=False)
class TablaHashInmutable:
    _cubetas: tuple[tuple[tuple[str, str], ...], ...]
    _cantidad: int

    def __init__(self, elementos: Iterable[tuple[str, str]], capacidad: int = 16):
        if capacidad <= 0:
            raise ValueError("Capacidad positiva requerida")
        cubetas: list[dict[str, str]] = [{} for _ in range(capacidad)]
        for clave, valor in elementos:
            if type(clave) is not str or type(valor) is not str:
                raise TypeError("Solo se admiten cadenas")
            cubetas[hash(clave) % capacidad][clave] = valor
        object.__setattr__(self, "_cubetas", tuple(tuple(c.items()) for c in cubetas))
        object.__setattr__(self, "_cantidad", sum(map(len, cubetas)))

    def __len__(self) -> int:
        return self._cantidad

    def __getitem__(self, clave: str) -> str:
        for k, valor in self._cubetas[hash(clave) % len(self._cubetas)]:
            if k == clave:
                return valor
        raise KeyError(clave)

    def __contains__(self, clave: str) -> bool:
        try:
            self[clave]
        except KeyError:
            return False
        return True

    def elementos(self) -> tuple[tuple[str, str], ...]:
        return tuple(par for cubeta in self._cubetas for par in cubeta)


if __name__ == '__main__':
    origen = [("a", "uno"), ("b", "dos"), ("a", "tres")]
    tabla = TablaHashInmutable(origen, 1)
    origen.clear()
    assert len(tabla) == 2
    assert tabla["a"] == "tres"
    assert "b" in tabla and "c" not in tabla
    try:
        tabla._cantidad = 0
    except AttributeError:
        pass
    else:
        raise AssertionError("La tabla debe ser inmutable")
    print(tabla.elementos())
