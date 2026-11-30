"""Ejercicio 291 — Buscar Elemento en Tabla.

Enunciado:
    Busca un elemento por clave en una tabla de hash y elimínalo
    si existe.

Solución:
    Utilizar cubetas con encadenamiento. Buscar únicamente en la
    cubeta correspondiente y eliminar el par encontrado.
    Devolver True si se elimina y False si la clave no existe.
"""

from Ejercicio_289 import TablaHash


class TablaHashEliminable(TablaHash):
    def buscar_y_eliminar(self, clave: str) -> bool:
        cubeta = self._cubetas[self._indice(clave)]
        for i, (existente, _) in enumerate(cubeta):
            if existente == clave:
                cubeta.pop(i)
                return True
        return False


if __name__ == '__main__':
    tabla = TablaHashEliminable(5)
    tabla.agregar("ab", None)
    tabla.agregar("ba", 20)
    assert tabla.buscar_y_eliminar("ab")
    assert not tabla.buscar_y_eliminar("ab")
    assert tabla.recuperar("ba") == 20
    try:
        tabla.recuperar("ab")
    except KeyError:
        pass
    else:
        raise AssertionError("La clave debería haberse eliminado")
    print(tabla.buscar_y_eliminar("ba"))
