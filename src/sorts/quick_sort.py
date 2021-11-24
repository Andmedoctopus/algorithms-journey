def swap_values(array, i, j):
    array[i], array[j] = array[j], array[i]


def partition(array, begin, end):
    last_value_index = end - 1
    compare_value = array[last_value_index]

    i = begin - 1

    for j in range(begin, end - 1):
        if compare_value >= array[j]:
            i += 1
            swap_values(array, i, j)
    i += 1
    swap_values(array, i, last_value_index)
    return i


def quick_sort(array, begin=None, end=None):
    if begin is None:
        begin = 0
    if end is None:
        end = len(array)
    if end - begin > 1:
        split_index = partition(array, begin, end)
        quick_sort(array, begin, split_index)
        quick_sort(array, split_index, end)
