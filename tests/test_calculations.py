import pytest
from app.calculation.calculation import CalculationFactory

@pytest.mark.parametrize("op, a, b, expected", [
    ('add', 2, 3, 5),
    ('subtract', 5, 3, 2),
    ('multiply', 2, 3, 6),
    ('divide', 6, 3, 2)
])
def test_calculation_factory(op, a, b, expected):
    calc = CalculationFactory.create_calculation(a, b, op)
    assert calc.perform() == expected

def test_invalid_operation():
    with pytest.raises(ValueError):
        CalculationFactory.create_calculation(2, 3, 'mod')
