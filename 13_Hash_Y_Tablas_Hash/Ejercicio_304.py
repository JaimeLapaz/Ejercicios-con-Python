"""Ejercicio 304 — Tabla de Hash con Búsqueda Aproximada.

Enunciado:
    Crea una tabla de hash para buscar elementos aproximados mediante LSH.

Solución:
    Usamos MinHash y bandas para recuperar candidatos entre conjuntos
    de palabras. Ordenamos los candidatos por similitud de Jaccard exacta.
    La búsqueda es probabilística y puede omitir vecinos similares.
"""
from hashlib import blake2b


class TablaLSH:
    def __init__(self, bandas: int = 16, filas: int = 4) -> None:
        if bandas < 1 or filas < 1:
            raise ValueError("Dimensiones positivas requeridas")
        self.bandas, self.filas = bandas, filas
        self._datos: dict[str, frozenset[str]] = {}
        self._cubetas: dict[tuple[int, tuple[int, ...]], set[str]] = {}

    def _firma(self, palabras: frozenset[str]) -> tuple[int, ...]:
        return tuple(min((int.from_bytes(blake2b(
            p.encode(), digest_size=8, key=i.to_bytes(8, "big")
        ).digest(), "big") for p in palabras), default=1 << 64)
            for i in range(self.bandas * self.filas))

    def _bandas(self, palabras: frozenset[str]):
        firma = self._firma(palabras)
        for i in range(self.bandas):
            yield i, firma[i*self.filas:(i+1)*self.filas]

    def insertar(self, nombre: str, palabras: set[str]) -> None:
        if nombre in self._datos:
            raise ValueError("Identificador duplicado")
        datos = frozenset(palabras)
        self._datos[nombre] = datos
        for banda in self._bandas(datos):
            self._cubetas.setdefault(banda, set()).add(nombre)

    def buscar(self, palabras: set[str], minimo: float = 0.5) -> list[tuple[str, float]]:
        if not 0 <= minimo <= 1:
            raise ValueError("Umbral fuera de rango")
        consulta = frozenset(palabras)
        candidatos: set[str] = set()
        for banda in self._bandas(consulta):
            candidatos.update(self._cubetas.get(banda, ()))
        resultados = []
        for nombre in candidatos:
            datos = self._datos[nombre]
            union = consulta | datos
            similitud = len(consulta & datos) / len(union) if union else 1.0
            if similitud >= minimo:
                resultados.append((nombre, similitud))
        return sorted(resultados, key=lambda par: (-par[1], par[0]))


if __name__ == '__main__':
    tabla = TablaLSH()
    tabla.insertar("a", {"python", "hash", "datos"})
    tabla.insertar("b", {"python", "hash", "datos", "listas"})
    tabla.insertar("c", {"cocina"})
    tabla.insertar("vacio", set())
    resultado = tabla.buscar({"python", "hash", "datos"})
    assert resultado[0] == ("a", 1.0)
    assert ("c", 0.0) not in resultado
    assert tabla.buscar(set()) == [("vacio", 1.0)]
    print(resultado)
