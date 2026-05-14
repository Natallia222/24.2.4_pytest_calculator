from calculator import Calculator

calc = Calculator()


def test_add():
    assert calc.add(1, 2) == 3


def test_subtract():
    assert calc.subtract(5, 2) == 3


def test_multiply():
    assert calc.multiply(3, 2) == 6
