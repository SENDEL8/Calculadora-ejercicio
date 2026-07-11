import math


def _dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir por cero")
    return a / b

def _modulo(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir por cero")
    return a % b

def _raiz(a):
    if a < 0:
        raise ValueError("No se puede calcular raíz de un negativo")
    return math.sqrt(a)


MAPE = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "×": lambda a, b: a * b,
    "÷": _dividir,
    "%": _modulo,
    "√": _raiz,
    "x²": lambda a: a * a,
    "x³": lambda a: a ** 3,
    "±": lambda a: -a,
}


def ejecutar(simbolo, *args):
    return MAPE[simbolo](*args)
