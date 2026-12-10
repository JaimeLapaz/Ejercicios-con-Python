"""Ejercicio 319.

Enunciado:
    Lee XML y extrae información específica.

Solución:
    Usa ElementTree para extraer textos por etiqueta.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

def extraer(ruta: Path, etiqueta: str) -> list[str]:
    return [n.text or "" for n in ET.parse(ruta).getroot().iter(etiqueta)]

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"datos.xml"
        p.write_text("<personas><nombre>Ana</nombre></personas>",encoding="utf-8")
        assert extraer(p,"nombre")==["Ana"]
