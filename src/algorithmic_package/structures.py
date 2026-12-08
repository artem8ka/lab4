from algorithmic_package.errors import EmptyStack


class Stack:
    '''Stack data structure'''

    def __init__(self):
        self._items = []

    def push(self, item) -> None:
        self._items.append(item)

    def pop(self):
        if len(self._items)==0:
            raise EmptyStack
        return self._items.pop()

    def top(self):
        if len(self._items)==0:
            raise EmptyStack
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return bool(self._items)