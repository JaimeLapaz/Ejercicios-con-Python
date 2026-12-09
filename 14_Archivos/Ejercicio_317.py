"""Ejercicio 317.

Enunciado:
    Encuentra la palabra más larga en un archivo de texto.

Solución:
    Recorremos el archivo línea a línea y extraemos palabras formadas
    por letras Unicode. En caso de empate conservamos la primera.
    Si no hay palabras devolvemos None.
"""
import re
from pathlib import Path
from tempfile import TemporaryDirectory


def palabra_mas_larga(ruta: str | Path) -> str | None:
    mayor = None
    with open(ruta, encoding="utf-8") as archivo:
        for linea in archivo:
            for coincidencia in re.finditer(r"[^\W\d_]+", linea):
                palabra = coincidencia.group()
                if mayor is None or len(palabra) > len(mayor):
                    mayor = palabra
    return mayor


if __name__ == '__main__':
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "texto.txt"
        ruta.write_text("Hola, programación.\n¡Extraordinario!\n", encoding="utf-8")
        assert palabra_mas_larga(ruta) == "Extraordinario"
        print(palabra_mas_larga(ruta))
        ruta.write_text("árbol avión", encoding="utf-8")
        assert palabra_mas_larga(ruta) == "árbol"
        ruta.write_text("123 !!!", encoding="utf-8")
        assert palabra_mas_larga(ruta) is None
