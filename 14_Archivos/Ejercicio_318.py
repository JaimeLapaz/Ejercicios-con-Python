"""Ejercicio 318.

Enunciado:
    Ordena nombres de un archivo y guárdalos en otro.

Solución:
    Lee nombres por línea y ordena sin distinguir mayúsculas.
"""
from pathlib import Path
from tempfile import TemporaryDirectory

def ordenar(origen: Path, destino: Path) -> None:
    nombres = [s.strip() for s in origen.read_text(encoding="utf-8").splitlines() if s.strip()]
    destino.write_text("".join(n+"\n" for n in sorted(nombres,key=str.casefold)),encoding="utf-8")

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        a,b = Path(d)/"a",Path(d)/"b"
        a.write_text("Luis\nAna\n",encoding="utf-8")
        ordenar(a,b)
        assert b.read_text(encoding="utf-8") == "Ana\nLuis\n"
