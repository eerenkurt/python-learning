import pytest
from fraction import to_percent


def test_exact():
    assert to_percent("1/4") == 25
    assert to_percent("0/10") == 0
    assert to_percent("8/8") == 100


def test_rounding():
    assert to_percent("1/3") == 33
    assert to_percent("1/6") == 17


def test_not_a_number():
    with pytest.raises(ValueError):
        to_percent("cat/4")


def test_zero_division():
    with pytest.raises(ZeroDivisionError):
        to_percent("1/0")
