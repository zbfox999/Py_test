"""
Doc
"""

def div(a: int, b: int):
    """xxx"""
    if b == 0:
        raise ZeroDivisionError()
    else:
        return a / b
