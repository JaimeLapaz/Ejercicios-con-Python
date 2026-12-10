"""Ejercicio 323.

Enunciado:
    Construye un árbol binario de búsqueda desde datos numéricos.

Solución:
    Inserta enteros separados por espacios en un árbol iterativo.
"""
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

@dataclass
class Nodo:
    valor: int
    izquierda: "Nodo | None" = None
    derecha: "Nodo | None" = None

def insertar(raiz: Nodo | None, valor: int) -> Nodo:
    if raiz is None:
        return Nodo(valor)
    actual=raiz
    while True:
        lado="izquierda" if valor<actual.valor else "derecha"
        hijo=getattr(actual,lado)
        if hijo is None:
            setattr(actual,lado,Nodo(valor))
            return raiz
        actual=hijo

def construir(ruta: Path) -> Nodo | None:
    raiz=None
    with ruta.open(encoding="utf-8") as f:
        for linea in f:
            for valor in linea.split():
                raiz=insertar(raiz,int(valor))
    return raiz

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"numeros"
        p.write_text("5 2 8",encoding="utf-8")
        r=construir(p)
        assert r and r.izquierda.valor==2 and r.derecha.valor==8
