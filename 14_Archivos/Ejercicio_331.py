"""Ejercicio 331.

Enunciado:
    Convierte coordenadas CSV a KML.

Solución:
    Genera XML KML con coordenadas longitud, latitud.
"""
import csv
import xml.etree.ElementTree as ET
from pathlib import Path
from tempfile import TemporaryDirectory

def convertir(origen: Path, destino: Path) -> None:
    raiz=ET.Element("kml",xmlns="http://www.opengis.net/kml/2.2")
    doc=ET.SubElement(raiz,"Document")
    with origen.open(encoding="utf-8",newline="") as f:
        for r in csv.DictReader(f):
            lat,lon=float(r["latitud"]),float(r["longitud"])
            if not (-90<=lat<=90 and -180<=lon<=180):
                raise ValueError("Coordenadas inválidas")
            marca=ET.SubElement(doc,"Placemark")
            ET.SubElement(marca,"name").text=r["nombre"]
            ET.SubElement(ET.SubElement(marca,"Point"),"coordinates").text=f"{lon},{lat},0"
    ET.ElementTree(raiz).write(destino,encoding="utf-8",xml_declaration=True)

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        a,b=Path(d)/"a.csv",Path(d)/"b.kml"
        a.write_text("nombre,latitud,longitud\nMadrid,40,-3\n",encoding="utf-8")
        convertir(a,b)
        assert "-3.0,40.0,0" in b.read_text(encoding="utf-8")
