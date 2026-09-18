import pytest

from calculadora import dividir, multiplicar, restar, sumar


def test_sumar():
    assert sumar(2, 2) == 4


def test_restar():
    assert restar(5, 3) == 2


def test_multiplicar():
    assert multiplicar(3, 4) == 12


def test_dividir():
    assert dividir(10, 2) == 5


def test_dividir_entre_cero():
    with pytest.raises(ValueError):
        dividir(1, 0)
