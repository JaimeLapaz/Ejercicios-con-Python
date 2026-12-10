"""Ejercicio 336.

Enunciado:
    Calcula saldos finales por cuenta.

Solución:
    Acumula importes con signo por cuenta, saldo inicial cero.
"""
import csv
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

def saldos(ruta: Path) -> dict[str,Decimal]:
    resultado={}
    with ruta.open(encoding="utf-8",newline="") as f:
        for r in csv.DictReader(f):
            cuenta=r["cuenta"]
            importe=Decimal(r["importe"])
            if not importe.is_finite():
                raise ValueError("Importe inválido")
            resultado[cuenta]=resultado.get(cuenta,Decimal(0))+importe
    return resultado

if __name__ == '__main__':
    with TemporaryDirectory() as d:
        p=Path(d)/"transacciones.csv"
        p.write_text("cuenta,importe\nA,10.50\nA,-2.25\nB,3\n",encoding="utf-8")
        assert saldos(p)=={"A":Decimal("8.25"),"B":Decimal(3)}
