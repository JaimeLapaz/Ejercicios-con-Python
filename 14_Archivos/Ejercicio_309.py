"""Ejercicio 309.

Enunciado:
    Cuenta la cantidad de líneas en un archivo de texto.

Solución:
    Recorremos el archivo línea a línea sin cargarlo entero en memoria.
    Las líneas vacías y la última línea sin salto también cuentan.
"""
from pathlib import Path
from tempfile import TemporaryDirectory


def contar_lineas(ruta: str | Path) -> int:
    with open(ruta, "r", encoding="utf-8") as archivo:
        return sum(1 for _ in archivo)


if __name__ == '__main__':
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "texto.txt"
        ruta.write_text("Primera\n\nTercera", encoding="utf-8")
        assert contar_lineas(ruta) == 3
        print(f"Número de líneas: {contar_lineas(ruta)}")
        ruta.write_text("", encoding="utf-8")
        assert contar_lineas(ruta) == 0
        ruta.write_text("Una\n", encoding="utf-8")
        assert contar_lineas(ruta) == 1
