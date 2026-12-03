"""Ejercicio 298 — Función de Hash Criptográfica.

Enunciado:
    Implementa una función de hash criptográfica, como SHA-256,
    y úsala para almacenar contraseñas de manera segura.

Solución:
    SHA-256 permite calcular huellas de datos. Para contraseñas usamos
    PBKDF2-HMAC-SHA256 con sal aleatoria individual y 600000 iteraciones,
    en lugar de SHA-256 directo, que resulta demasiado rápido.
    Guardamos la sal y la huella, nunca la contraseña original.
"""

import hashlib
import hmac
import secrets

ITERACIONES = 600_000


def sha256(texto: str) -> str:
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def guardar_contrasena(contrasena: str) -> str:
    sal = secrets.token_bytes(16)
    huella = hashlib.pbkdf2_hmac(
        "sha256", contrasena.encode("utf-8"), sal, ITERACIONES
    )
    return f"pbkdf2_sha256${ITERACIONES}${sal.hex()}${huella.hex()}"


def verificar_contrasena(contrasena: str, registro: str) -> bool:
    """Comprueba un registro sin comparar huellas mediante ==."""
    try:
        algoritmo, rondas, sal_hex, huella_hex = registro.split("$")
        iteraciones = int(rondas)
        sal = bytes.fromhex(sal_hex)
        esperada = bytes.fromhex(huella_hex)
        if (algoritmo != "pbkdf2_sha256" or
                not 600_000 <= iteraciones <= 2_000_000 or
                len(sal) != 16 or len(esperada) != 32):
            return False
    except ValueError:
        return False

    calculada = hashlib.pbkdf2_hmac(
        "sha256", contrasena.encode("utf-8"), sal, iteraciones
    )
    return hmac.compare_digest(calculada, esperada)


if __name__ == '__main__':
    assert sha256("abc") == (
        "ba7816bf8f01cfea414140de5dae2223"
        "b00361a396177a9cb410ff61f20015ad"
    )
    registro = guardar_contrasena("Ejemplo-123")
    assert registro != guardar_contrasena("Ejemplo-123")
    assert verificar_contrasena("Ejemplo-123", registro)
    assert not verificar_contrasena("incorrecta", registro)
    assert not verificar_contrasena("Ejemplo-123", "registro inválido")
    print("Pruebas de hash y verificación correctas.")
