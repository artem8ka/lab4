import pytest

from algorithmic_package.sorting import heap_sort, insertion_sort


@pytest.mark.parametrize("func", [insertion_sort, heap_sort])
@pytest.mark.parametrize("data", [
    [],
    [5],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [3, 1, 3, 2, 1],
    [-5, -2, -8, 0, 3],
    [6, 1, 2, 4, 5, 9, 3],
    [2, 2, 2, 2],
    ["banana", "apple", "cherry"],
    [2.5, 1, 3.7, -4]])

def test_sorting(func, data):
    original = data.copy()
    result = func(data)

    assert result == sorted(original)
    assert data == original
    assert result is not data


@pytest.mark.parametrize("func", [insertion_sort, heap_sort])
@pytest.mark.parametrize("data", [
    [1, "abc"],
    [None, 5],
    [3, 2, "hello"]])

def test_sorting_invalid_type(func, data):
    with pytest.raises(TypeError):
        func(data)