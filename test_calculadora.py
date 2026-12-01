import pytest 
from calculadora import suma,resta,multiplicacion,division

def test_suma():
    assert suma(2,4)==6

def test_resta():
    assert resta(4,2)==2

def test_multiplicacion():
    assert multiplicacion(2,4)==8

def test_division():
    assert division(8,4)==2