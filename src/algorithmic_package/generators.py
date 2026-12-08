import random

from algorithmic_package.errors import NegativeSize


def generate_random(size: int, seed: int | None = None) -> list[int]:
    '''Generate a list of random integers'''

    if size < 0:
        raise NegativeSize

    random_for_generator = random.Random(seed)

    return [random_for_generator.randint(-10000, 10000) for i in range(size)]

def generate_sorted(size: int, seed: int | None = None) -> list[int]:
    '''Generate a sorted list of random integers'''

    return sorted(generate_random(size, seed))

def generate_reversed(size: int, seed: int | None = None) -> list[int]:
    '''Generate a reverse-sorted list of random integers'''

    return sorted(generate_random(size, seed), reverse=True)

def generate_almost_sorted(size: int, seed: int | None = None) -> list[int]:
    '''Generate almost sorted list of random integers'''

    result = generate_sorted(size, seed)

    if size < 2:
        return result

    random_for_generator = random.Random(seed)
    swap_count = random_for_generator.randint(1, 1 + size//10)

    for i in range(swap_count):
        idx1 = random_for_generator.randint(0, size-1)
        idx2 = random_for_generator.randint(0, size-1)

        if idx1 == idx2:
            idx2 = (idx2 + 1) % size

        result[idx1], result[idx2] = result[idx2], result[idx1]

    return result


def generate_duplicates(size: int, seed: int | None = None) -> list[int]:
    '''Generate a list with many duplicate values'''

    if size < 0:
        raise NegativeSize

    random_for_generator = random.Random(seed)
    different_nums_count = 1 + size//10
    nums_list = [random_for_generator.randint(-10000, 10000)
                 for i in range(different_nums_count)]

    return [nums_list[random_for_generator.randint(0, different_nums_count-1)]
            for i in range(size)]