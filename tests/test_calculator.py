import pytest
from src.calculator import add, subtract, multiply, divide

def test_add():
    assert add(1, 2) == 3

def test_subtract():
    assert subtract(5, 3) == 2

def test_multiply_basic():
    assert multiply(3, 4) == 12
    assert multiply(0, 5) == 0
    assert multiply(-2, 3) == -6
    assert multiply(2.5, 4) == 10.0

def test_divide_basic():
    assert divide(10, 2) == 5.0
    assert divide(0, 5) == 0.0
    assert divide(-10, 2) == -5.0
    assert divide(7, 2) == 3.5

def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(1, 0)
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(0, 0)
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(-5, 0)
