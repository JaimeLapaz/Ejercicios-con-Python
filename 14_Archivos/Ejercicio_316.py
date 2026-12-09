"""Ejercicio 316.

Enunciado:
    Calcula la suma de todos los números en un archivo de números
    separados por comas.

Solución:
    Leemos las filas con csv.reader y acumulamos números Decimal
    para evitar errores de representación binaria de los decimales.
    Rechazamos campos vacíos y números no finitos.
"""
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
from tempfile import TemporaryDirectory


def sumar_numeros(ruta: str | Path) -> Decimal:
    total = Decimal(0)
    with open(ruta, encoding="utf-8", newline="") as archivo:
        lector = csv.reader(archivo)
        for fila in lector:
            for campo in fila:
                try:
                    numero = Decimal(campo.strip())
                except InvalidOperation as error:
                    raise ValueError(f"Número inválido en línea {lector.line_num}") from error
                if not numero.is_finite():
                    raise ValueError("Se requieren números finitos")
                total += numero
    return total


if __name__ == '__main__':
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "numeros.txt"
        ruta.write_text("1, 2.5,-3\n0.1,0.2", encoding="utf-8")
        assert sumar_numeros(ruta) == Decimal("0.8")
        print(sumar_numeros(ruta))
        ruta.write_text("", encoding="utf-8")
        assert sumar_numeros(ruta) == 0
        ruta.write_text("1,error", encoding="utf-8")
        try:
            sumar_numeros(ruta)
        except ValueError:
            pass
        else:
            raise AssertionError("Número inválido")
