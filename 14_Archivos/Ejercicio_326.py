"""Ejercicio 326.

Enunciado:
    Busca correos electrónicos válidos en texto.

Solución:
    Usa una expresión regular práctica; no verifica existencia ni todo RFC.
"""
import re
from pathlib import Path
from tempfile import TemporaryDirectory

def correos(ruta: Path) -> list[str]:
    patron=re.compile(r"(?<![\w.+-])[A-Za-z0-9_+-]+(?:\.[A-Za-z0-9_+-]+)*@(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,63}(?![\w-])")
    return patron.findall(ruta.read_text(encoding="utf-8"))

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"texto"
        p.write_text("Ana: ana@example.com; incorrecto: a@b",encoding="utf-8")
        assert correos(p)==["ana@example.com"]
        print(*correos(p))
