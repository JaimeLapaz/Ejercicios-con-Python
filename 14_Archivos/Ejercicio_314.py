"""Ejercicio 314.

Enunciado:
    Guarda datos en un archivo CSV a partir de una lista de diccionarios.

Solución:
    Usamos DictWriter con los encabezados del primer diccionario.
    Validamos que todas las filas tengan los mismos campos.
"""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory


def escribir_csv(ruta: str | Path, datos: list[dict[str, str]]) -> None:
    campos = list(datos[0]) if datos else []
    if datos and (not campos or any(not campo for campo in campos)):
        raise ValueError("Se requieren encabezados no vacíos")
    if any(set(fila) != set(campos) for fila in datos):
        raise ValueError("Las filas deben tener los mismos campos")
    with open(ruta, "w", encoding="utf-8", newline="") as archivo:
        if campos:
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()
            escritor.writerows(datos)


if __name__ == '__main__':
    with TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "personas.csv"
        datos = [{"nombre": "Ana", "ciudad": "Madrid, España"},
                 {"nombre": "José", "ciudad": "Granada"}]
        escribir_csv(ruta, datos)
        with ruta.open(encoding="utf-8", newline="") as archivo:
            assert list(csv.DictReader(archivo)) == datos
        print(ruta.read_text(encoding="utf-8"))
        escribir_csv(ruta, [])
        assert ruta.read_text(encoding="utf-8") == ""
