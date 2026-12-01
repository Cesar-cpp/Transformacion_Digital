"""
Módulo: promedio.py
Autor: Cesar
Descripción: Función para calcular el promedio (media aritmética) de una lista de números.
"""


def calcular_promedio(numeros):
    """
    Calcula el promedio (media aritmética) de una lista de números.

    El promedio se obtiene sumando todos los elementos y dividiendo
    el resultado para la cantidad de elementos.

    Parámetros:
        numeros (list[int | float]): lista de valores numéricos.

    Retorna:
        float: el promedio de los números de la lista.

    Excepciones:
        ValueError: si la lista está vacía.
        TypeError: si algún elemento no es numérico.

    Ejemplos:
        >>> calcular_promedio([10, 20, 30])
        20.0
        >>> calcular_promedio([7.5, 8.0, 9.5])
        8.333333333333334
    """
    if len(numeros) == 0:
        raise ValueError("La lista está vacía: no se puede calcular el promedio.")

    for valor in numeros:
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError(f"Valor no numérico encontrado: {valor!r}")

    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    notas = [8.5, 9.0, 7.5, 10, 6.5]
    print(f"Notas: {notas}")
    print(f"Promedio: {calcular_promedio(notas):.2f}")
