import pytest
from app.operation.operations import Operation

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (-1, 1, 0),
    (0, 0, 0)
])
def test_add(a, b, expected):
    assert Operation.add(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (5, 2, 3),
    (2, 5, -3)
])
def test_subtract(a, b, expected):
    assert Operation.subtract(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 6),
    (0, 10, 0)
])
def test_multiply(a, b, expected):
    assert Operation.multiply(a, b) == expected

def test_divide():
    assert Operation.divide(6, 2) == 3
    with pytest.raises(ZeroDivisionError):
        Operation.divide(5, 0)
