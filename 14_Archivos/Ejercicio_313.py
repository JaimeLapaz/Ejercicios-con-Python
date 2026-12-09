"""Ejercicio 313.

Enunciado:
    Crea un archivo de texto y escribe una lista de nombres en él.

Solución:
    Escribimos un nombre por línea en UTF-8, reemplazando el contenido.
"""
from pathlib import Path
from tempfile import TemporaryDirectory


def escribir_nombres(ruta: str | Path, nombres: list[str]) -> None:
    if any("\n" in nombre or "\r" in nombre for nombre in nombres):
        raise ValueError("Cada nombre debe ocupar una sola línea")
    with open(ruta, "w", encoding="utf-8") as archivo:
        for nombre in nombres:
            archivo.write(nombre + "\n")


if __name__ == '__main__':
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "nombres.txt"
        escribir_nombres(ruta, ["Ana", "José", "María"])
        assert ruta.read_text(encoding="utf-8").splitlines() == ["Ana", "José", "María"]
        print(ruta.read_text(encoding="utf-8"))
        escribir_nombres(ruta, [])
        assert ruta.read_text(encoding="utf-8") == ""
