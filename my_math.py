"""
Doc
"""

def div(a: int, b: int):
    """xxx"""
    if b == 0:
        raise ZeroDivisionError()
    else:
        return a / b

def sub(a: int, b: int):
    """yyy"""
    return round(a - b)
