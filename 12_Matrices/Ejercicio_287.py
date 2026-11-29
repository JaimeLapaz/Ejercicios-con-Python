"""Ejercicio 287 — Matrices Tensoriales.

Enunciado:
    Implementa operaciones y cálculos con matrices tensoriales de orden superior.

Solución:
    Representar tensores densos de orden arbitrario mediante una forma
    (dimensiones) y una tupla plana de valores en orden por filas.
    Implementar acceso por índices, suma, producto por escalar, permutación
    de ejes, producto tensorial y contracción entre dos tensores.
    Una forma vacía representa un escalar; los ejes tienen tamaño positivo.
"""
from dataclasses import dataclass
from itertools import product
from math import prod, fsum


@dataclass(frozen=True)
class Tensor:
    """Tensor denso e inmutable, sin dependencias externas."""

    forma: tuple[int, ...]
    datos: tuple[float, ...]

    def __post_init__(self) -> None:
        if any(type(n) is not int or n <= 0 for n in self.forma):
            raise ValueError("Las dimensiones deben ser enteros positivos")
        if len(self.datos) != prod(self.forma):
            raise ValueError("La cantidad de datos no coincide con la forma")

    @property
    def orden(self) -> int:
        return len(self.forma)

    def __getitem__(self, indices: tuple[int, ...]) -> float:
        """Convierte un índice multidimensional en una posición plana."""
        if len(indices) != self.orden:
            raise IndexError("Número incorrecto de índices")
        posicion = 0
        for indice, dimension in zip(indices, self.forma):
            if type(indice) is not int or not 0 <= indice < dimension:
                raise IndexError("Índice fuera de rango")
            posicion = posicion * dimension + indice
        return self.datos[posicion]

    def sumar(self, otro: "Tensor") -> "Tensor":
        if self.forma != otro.forma:
            raise ValueError("Los tensores deben tener la misma forma")
        return Tensor(self.forma, tuple(a + b for a, b in
                                        zip(self.datos, otro.datos)))

    def escalar(self, factor: float) -> "Tensor":
        return Tensor(self.forma, tuple(factor * x for x in self.datos))

    def permutar(self, ejes: tuple[int, ...]) -> "Tensor":
        """El nuevo eje i corresponde al antiguo eje ejes[i]."""
        if sorted(ejes) != list(range(self.orden)):
            raise ValueError("Se requiere una permutación de todos los ejes")
        forma = tuple(self.forma[e] for e in ejes)
        inversa = tuple(ejes.index(e) for e in range(self.orden))
        datos = tuple(self[tuple(indice[e] for e in inversa)]
                      for indice in product(*(range(n) for n in forma)))
        return Tensor(forma, datos)

    def producto_tensorial(self, otro: "Tensor") -> "Tensor":
        """Producto exterior: concatena las formas de ambos tensores."""
        return Tensor(self.forma + otro.forma,
                      tuple(a * b for a in self.datos for b in otro.datos))

    def contraer(self, otro: "Tensor", eje_a: int, eje_b: int) -> "Tensor":
        """Suma productos sobre dos ejes de igual longitud.

        Los ejes libres del primer tensor preceden a los del segundo.
        Con matrices y ejes 1 y 0 equivale al producto matricial.
        El coste es O(N*K*(orden_a+orden_b)), con N valores de salida
        y K la longitud del eje contraído.
        """
        if not 0 <= eje_a < self.orden or not 0 <= eje_b < otro.orden:
            raise ValueError("Eje fuera de rango")
        k = self.forma[eje_a]
        if k != otro.forma[eje_b]:
            raise ValueError("Los ejes contraídos deben tener igual tamaño")
        libre_a = self.forma[:eje_a] + self.forma[eje_a + 1:]
        libre_b = otro.forma[:eje_b] + otro.forma[eje_b + 1:]
        forma = libre_a + libre_b
        datos = []
        for indice in product(*(range(n) for n in forma)):
            a = indice[:len(libre_a)]
            b = indice[len(libre_a):]
            datos.append(fsum(
                self[a[:eje_a] + (i,) + a[eje_a:]] *
                otro[b[:eje_b] + (i,) + b[eje_b:]]
                for i in range(k)
            ))
        return Tensor(forma, tuple(datos))


if __name__ == '__main__':
    t = Tensor((2, 2, 3), tuple(range(12)))
    assert t.orden == 3
    assert t[1, 0, 2] == 8
    assert t.sumar(t) == t.escalar(2)
    p = t.permutar((2, 0, 1))
    assert p.forma == (3, 2, 2)
    assert p[2, 1, 0] == 8
    assert p.permutar((1, 2, 0)) == t

    a = Tensor((2, 3), (1, 2, 3, 4, 5, 6))
    b = Tensor((3, 2), (7, 8, 9, 10, 11, 12))
    assert a.contraer(b, 1, 0) == Tensor((2, 2), (58, 64, 139, 154))

    v = Tensor((3,), (1, 2, 3))
    assert v.contraer(v, 0, 0) == Tensor((), (14,))
    assert v.producto_tensorial(v) == Tensor(
        (3, 3), (1, 2, 3, 2, 4, 6, 3, 6, 9))
    resultado = t.contraer(v, 2, 0)
    assert resultado == Tensor((2, 2), (8, 26, 44, 62))
    assert Tensor((), (5,))[()] == 5

    for operacion in (
        lambda: Tensor((2, 0), ()),
        lambda: Tensor((2,), (1,)),
        lambda: t.sumar(v),
        lambda: t.permutar((0, 0, 1)),
        lambda: t.contraer(v, 0, 0),
        lambda: t[2, 0, 0],
    ):
        try:
            operacion()
        except (ValueError, IndexError):
            pass
        else:
            raise AssertionError("Entrada inválida no rechazada")

    print("Contracción de un tensor de orden 3 con un vector:", resultado)
    print("Ejercicio 287: pruebas superadas")
