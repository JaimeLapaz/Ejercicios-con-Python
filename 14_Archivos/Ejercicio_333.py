"""Ejercicio 333.

Enunciado:
    Extrae datos de imágenes de un ZIP.

Solución:
    Lee metadatos de cabecera PNG sin extraer archivos; otros formatos se omiten.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import struct

def imagenes(ruta: Path) -> list[tuple[str,int,int,int]]:
    resultado=[]
    with ZipFile(ruta) as z:
        for info in z.infolist():
            if info.is_dir():
                continue
            with z.open(info) as f:
                cabecera=f.read(24)
            if len(cabecera)==24 and cabecera[:8]==b"\x89PNG\r\n\x1a\n" and cabecera[8:16]==b"\x00\x00\x00\rIHDR":
                ancho,alto=struct.unpack(">II",cabecera[16:24])
                if ancho and alto:
                    resultado.append((info.filename,ancho,alto,info.file_size))
    return resultado

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"imagenes.zip"
        with ZipFile(p,"w") as z:
            z.writestr("a.png",b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"+struct.pack(">II",20,10))
            z.writestr("texto.txt","hola")
        assert imagenes(p)[0][:3]==("a.png",20,10)
