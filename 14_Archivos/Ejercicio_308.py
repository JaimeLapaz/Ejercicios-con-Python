"""Ejercicio 308.

Enunciado:
    Lee un archivo de texto y muestra su contenido en la consola.

Solución:
    Abrimos el archivo en modo lectura con codificación UTF-8 y
    mostramos su contenido sin añadir saltos de línea adicionales.
"""
from pathlib import Path
from tempfile import TemporaryDirectory


def leer_archivo(ruta: str | Path) -> str:
    with open(ruta, "r", encoding="utf-8") as archivo:
        return archivo.read()


def mostrar_archivo(ruta: str | Path) -> None:
    print(leer_archivo(ruta), end="")


if __name__ == '__main__':
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "texto.txt"
        texto = "Hola, Python.\nLectura de archivos.\n"
        ruta.write_text(texto, encoding="utf-8")
        assert leer_archivo(ruta) == texto
        mostrar_archivo(ruta)
        ruta.write_text("", encoding="utf-8")
        assert leer_archivo(ruta) == ""
