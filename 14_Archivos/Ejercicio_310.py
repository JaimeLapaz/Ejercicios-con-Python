"""Ejercicio 310.

Enunciado:
    Encuentra y muestra las palabras únicas en un archivo de texto.

Solución:
    Extraemos secuencias de letras con una expresión regular Unicode,
    ignoramos mayúsculas y acumulamos las palabras en un conjunto.
    Mostramos las palabras distintas en orden alfabético.
"""
import re
from pathlib import Path
from tempfile import TemporaryDirectory


def palabras_unicas(ruta: str | Path) -> set[str]:
    palabras: set[str] = set()
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            palabras.update(re.findall(r"[^\W\d_]+", linea.casefold()))
    return palabras


if __name__ == '__main__':
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "texto.txt"
        ruta.write_text("Hola, hola. ¡Python!\nÁrbol árbol 123", encoding="utf-8")
        resultado = palabras_unicas(ruta)
        assert resultado == {"hola", "python", "árbol"}
        print(", ".join(sorted(resultado)))
        ruta.write_text("123 !!!", encoding="utf-8")
        assert palabras_unicas(ruta) == set()
