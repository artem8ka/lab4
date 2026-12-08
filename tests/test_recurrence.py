import pytest

from algorithmic_package.recurrence import gcd_iterative, gcd_recursive


@pytest.mark.parametrize("func", [gcd_recursive, gcd_iterative])
@pytest.mark.parametrize("a, b, expected", [
    (48, 18, 6),
    (18, 48, 6),
    (7, 13, 1),
    (0, 0, 0),
    (48, 0, 48),
    (0, 48, 48),
    (-48, 18, 6),
    (-48, -18, 6)])

def test_gcd_recursive(func, a, b, expected):
    assert func(a, b) == expected


@pytest.mark.parametrize("func", [gcd_recursive, gcd_iterative])

def test_gcd_invalid_type(func):
    with pytest.raises(TypeError):
        func("48", 18)