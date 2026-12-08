def insertion_sort(user_list: list) -> list:
    '''Return new sorted list using insertion sort'''

    result = user_list.copy()

    for i in range(1, len(result)):
        current = result[i]
        idx = i - 1
        while idx >= 0 and result[idx] > current:
            result[idx+1] = result[idx]
            idx -= 1

        result[idx+1] = current

    return result


def sift_down(lst: list, heap_size: int, idx: int) -> None:
    '''Bring heap to form max heap'''

    while True:
        left = idx*2 + 1
        right = idx*2 + 2
        largest = idx

        if left < heap_size and lst[left] > lst[largest]:
            largest = left

        if right < heap_size and lst[right] > lst[largest]:
            largest = right

        if largest == idx:
            break

        lst[idx], lst[largest] = lst[largest], lst[idx]
        idx = largest

def heap_sort(user_list: list) -> list:
    '''Return new sorted list using heap sort'''

    result = user_list.copy()
    list_len = len(result)

    for i in range((list_len - 2)//2, -1, -1):
        sift_down(result, list_len, i)

    for idx in range(list_len-1, 0, -1):
        result[idx], result[0] = result[0], result[idx]
        sift_down(result, idx, 0)

    return result