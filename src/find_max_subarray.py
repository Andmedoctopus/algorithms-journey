from dataclasses import dataclass


@dataclass
class SearchResult:
    array: list
    max_sum: int


def calc_sum_array(array, range_func):
    array_sum = float("-inf")
    sum_value = 0
    for i in range_func:
        sum_value += array[i]
        if sum_value > array_sum:
            array_sum = sum_value
            max_index = i
    return (max_index, array_sum)


def find_max_corssing(array):
    mid = len(array) // 2

    max_left_index, left_sum = calc_sum_array(array, reversed(range(mid)))
    max_right_index, right_sum = calc_sum_array(array, range(mid, len(array)))

    return SearchResult(
        array=array[max_left_index : max_right_index + 1], max_sum=right_sum + left_sum
    )


def find_max_subarray(array):
    if not array:
        return SearchResult(array=array, max_sum=0)
    if len(array) == 1:
        return SearchResult(array=array, max_sum=array[0])

    mid = len(array) // 2

    left_result = find_max_subarray(array[mid:])
    right_result = find_max_subarray(array[:mid])
    cross_result = find_max_corssing(array)

    return max(left_result, right_result, cross_result, key=lambda x: x.max_sum)
