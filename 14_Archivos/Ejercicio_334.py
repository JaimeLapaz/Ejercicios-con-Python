"""Ejercicio 334.

Enunciado:
    Calcula estadísticas de acceso web por usuario.

Solución:
    Lee formato de acceso común y usa IP cuando no hay usuario autenticado.
"""
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

def estadisticas(ruta: Path) -> dict[str,int]:
    usuarios=Counter()
    with ruta.open(encoding="utf-8") as f:
        for linea in f:
            campos=linea.split(maxsplit=3)
            if len(campos)>=4:
                usuario=campos[2] if campos[2]!="-" else campos[0]
                usuarios[usuario]+=1
    return dict(usuarios)

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"access.log"
        p.write_text('127.0.0.1 - ana [fecha] "GET /" 200 10\n127.0.0.1 - ana [fecha] "GET /a" 200 10\n',encoding="utf-8")
        assert estadisticas(p)=={"ana":2}
