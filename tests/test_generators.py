import pytest

from algorithmic_package.errors import NegativeSize
from algorithmic_package.generators import (
    generate_almost_sorted,
    generate_duplicates,
    generate_random,
    generate_reversed,
    generate_sorted,
)

generators = [generate_random, generate_sorted, generate_reversed,
              generate_almost_sorted, generate_duplicates]


@pytest.mark.parametrize("func", generators)
@pytest.mark.parametrize("size", [0, 1, 2, 12, 52])

def test_generator_size(func, size):
    result = func(size, seed=42)

    assert len(result) == size


@pytest.mark.parametrize("func", generators)
@pytest.mark.parametrize("seed", [4, 0, -14])

def test_generator_seed(func, seed):
    assert func(100, seed) == func(100, seed)


@pytest.mark.parametrize("func", generators)

def test_generator_negative_size(func):
    with pytest.raises(NegativeSize):
        func(-1234)


@pytest.mark.parametrize("func, reverse", [
    (generate_sorted, False),
    (generate_reversed, True)])

def test_generator_order(func, reverse):
    result = func(100, seed=42)

    assert result == sorted(result, reverse=reverse)


@pytest.mark.parametrize("size", [0, 1, 5, 15, 110])
def test_almost_sorted(size):
    result = generate_almost_sorted(size, seed=42)
    original = generate_sorted(size, seed=42)

    assert sorted(result) == original