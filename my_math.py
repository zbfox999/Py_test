"""
Doc
"""


def div(a: int, b: int):
    """xxxz"""
    if b == 0:
        raise ZeroDivisionError()
    else:
        return a / b


def mul(a: int, b: int):
    """xxxx"""
    return a * b


def sub(a: int, b: int):
    """yyyy"""
    return round(a - b)
