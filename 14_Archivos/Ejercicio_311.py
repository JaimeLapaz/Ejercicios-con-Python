"""Ejercicio 311.

Enunciado:
    Lee un archivo CSV y almacena sus datos en una lista de diccionarios.

Solución:
    Usamos csv.DictReader para asociar cada campo con su encabezado.
    Conservamos los valores como cadenas y rechazamos filas irregulares.
"""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory


def leer_csv(ruta: str | Path) -> list[dict[str, str]]:
    with open(ruta, "r", encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        campos = lector.fieldnames
        if campos is None:
            return []
        if any(not campo for campo in campos) or len(set(campos)) != len(campos):
            raise ValueError("Encabezados vacíos o duplicados")
        resultado: list[dict[str, str]] = []
        for fila in lector:
            if None in fila or any(valor is None for valor in fila.values()):
                raise ValueError(f"Fila irregular: {lector.line_num}")
            resultado.append(dict(fila))
        return resultado


if __name__ == '__main__':
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "personas.csv"
        ruta.write_text('nombre,ciudad\nAna,"Madrid, España"\nLuis,Granada\n',
                        encoding="utf-8")
        datos = leer_csv(ruta)
        assert datos == [{"nombre": "Ana", "ciudad": "Madrid, España"},
                         {"nombre": "Luis", "ciudad": "Granada"}]
        print(datos)
        ruta.write_text("nombre,ciudad\n", encoding="utf-8")
        assert leer_csv(ruta) == []
        ruta.write_text("nombre,ciudad\nAna\n", encoding="utf-8")
        try:
            leer_csv(ruta)
        except ValueError:
            pass
        else:
            raise AssertionError("Fila incompleta")
