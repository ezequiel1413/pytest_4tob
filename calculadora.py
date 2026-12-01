def suma (a,b):
    return a+b
def resta (a,b):
    return a-b
def multiplicacion (a,b):
    return a*b
def division (a,b):
    if b == 0:
        raise ValueError("no se puede dividir para 0")
    return a/b