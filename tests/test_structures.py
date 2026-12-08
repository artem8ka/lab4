import pytest

from algorithmic_package.errors import EmptyStack
from algorithmic_package.structures import Stack


def test_empty_stack():
    stack = Stack()

    assert len(stack) == 0
    assert bool(stack) is False


@pytest.mark.parametrize("item", [10, -5, 0, "hello", None, False])

def test_push(item):
    stack = Stack()
    stack.push(item)

    assert len(stack) == 1
    assert bool(stack) is True
    assert stack.top() == item


@pytest.mark.parametrize("data", [
    [1, 2, 3],
    [5],
    [1, 1, 1],
    [-1, 0, -5],
    ["a", "b", "c"],
    [1, "hello", None]])

def test_pop(data):
    stack = Stack()

    for item in data:
        stack.push(item)

    assert len(stack) == len(data)

    for item in reversed(data):
        assert stack.pop() == item

    assert len(stack) == 0
    assert bool(stack) is False


def test_top():
    stack = Stack()
    stack.push(10)
    stack.push(20)

    assert stack.top() == 20
    assert len(stack) == 2


@pytest.mark.parametrize("method", [Stack.pop, Stack.top])

def test_empty_stack_error(method):
    stack = Stack()

    with pytest.raises(EmptyStack):
        method(stack)