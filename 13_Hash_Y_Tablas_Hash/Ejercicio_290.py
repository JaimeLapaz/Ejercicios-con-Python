"""Ejercicio 290 — Colisión de Hash.

Enunciado:
    Diseña una función de hash básica que cause colisiones
    y un método para manejarlas.

Solución:
    Usar la longitud de la clave módulo la capacidad y resolver
    colisiones mediante sondeo lineal. Se limita el recorrido a
    la capacidad para detectar una tabla llena.
"""


class TablaSondeo:
    def __init__(self, capacidad: int = 5) -> None:
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser positiva")
        self._datos: list[tuple[str, int] | None] = [None] * capacidad

    def indice(self, clave: str) -> int:
        return len(clave) % len(self._datos)

    def agregar(self, clave: str, valor: int) -> None:
        for paso in range(len(self._datos)):
            i = (self.indice(clave) + paso) % len(self._datos)
            par = self._datos[i]
            if par is None or par[0] == clave:
                self._datos[i] = (clave, valor)
                return
        raise OverflowError("Tabla llena")

    def recuperar(self, clave: str) -> int:
        for paso in range(len(self._datos)):
            i = (self.indice(clave) + paso) % len(self._datos)
            par = self._datos[i]
            if par is None:
                break
            if par[0] == clave:
                return par[1]
        raise KeyError(clave)


if __name__ == '__main__':
    tabla = TablaSondeo(3)
    assert tabla.indice("sol") == tabla.indice("mar")
    for clave, valor in [("sol", 1), ("mar", 2), ("luz", 3)]:
        tabla.agregar(clave, valor)
    assert tabla.recuperar("mar") == 2
    tabla.agregar("luz", 4)
    assert tabla.recuperar("luz") == 4
    try:
        tabla.agregar("pez", 5)
    except OverflowError:
        pass
    else:
        raise AssertionError("Se esperaba OverflowError")
    print(tabla.recuperar("sol"))
