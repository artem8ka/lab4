def gcd_recursive(first_num: int, second_num: int) -> int:
    '''Recursive function for the Euclid algorithm'''

    if not isinstance(first_num, int) or not isinstance(second_num, int):
        raise TypeError("Arguments must be integers")

    if first_num == 0:
        return abs(second_num)

    if second_num == 0:
        return abs(first_num)

    return gcd_recursive(second_num, first_num % second_num)


def gcd_iterative(first_num: int, second_num: int) -> int:
    '''Iterative function for the Euclid algorithm'''

    if not isinstance(first_num, int) or not isinstance(second_num, int):
        raise TypeError("Arguments must be integers")

    while second_num != 0:
        a = first_num
        b = second_num
        first_num = b
        second_num = a % b

    return abs(first_num)