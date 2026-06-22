"""Utilidades básicas de ejemplo."""


def saludar(nombre):
    """Devuelve un saludo personalizado."""
    return f"¡Hola, {nombre}! Bienvenido al proyecto."


def sumar(a, b):
    """Suma dos números y devuleve el resultado."""
    return a + b


def es_par(numero):
    """Verifica si un número es par."""
    return numero % 2 == 0


if __name__ == "__main__":
    print(saludar("Javier"))
    print(f"2 + 3 = {sumar(2, 3)}")
    print(f"¿4 es par? {es_par(4)}")
