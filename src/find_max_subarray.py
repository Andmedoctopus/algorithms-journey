from dataclasses import dataclass


@dataclass
class SearchResult:
    array: list
    max_sum: int


def find_max_corssing(array):
    left_sum = right_sum = float("-inf")
    sum_value = 0
    mid = len(array) // 2
    for i in reversed(range(mid)):
        sum_value += array[i]
        if sum_value > left_sum:
            left_sum = sum_value
            max_left_index = i

    sum_value = 0
    for i in range(mid, len(array)):
        sum_value += array[i]
        if sum_value > right_sum:
            right_sum = sum_value
            max_right_index = i

    return SearchResult(
        array=array[max_left_index : max_right_index + 1], max_sum=right_sum + left_sum
    )


def find_max_subarray(array):
    if len(array) == 1:
        return SearchResult(array=array, max_sum=array[0])

    mid = len(array) // 2

    left_result = find_max_subarray(array[mid:])
    right_result = find_max_subarray(array[:mid])
    cross_result = find_max_corssing(array)

    return max(left_result, right_result, cross_result, key=lambda x: x.max_sum)
