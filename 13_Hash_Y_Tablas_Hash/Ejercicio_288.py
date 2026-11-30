"""Ejercicio 288 — Función de Hash Simple.

Enunciado:
    Convierte una cadena en un entero sumando los valores ASCII.

Solución:
    Utilizar ord para obtener el código de cada carácter y sumar.
    Para caracteres no ASCII se utiliza su código Unicode.
    No es una función criptográfica.
"""


def hash_simple(texto: str) -> int:
    return sum(ord(caracter) for caracter in texto)


if __name__ == '__main__':
    assert hash_simple("ABC") == 198
    assert hash_simple("") == 0
    assert hash_simple("abc") == hash_simple("cba")
    assert hash_simple("ñ") == 241
    print(hash_simple("Python"))
