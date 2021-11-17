from dataclasses import dataclass


@dataclass
class SearchResult:
    left_index: int
    right_index: int
    max_sum: int


def find_max_corssing(array, low, mid, high):
    left_sum = right_sum = float("-inf")
    sum_value = 0
    for i in reversed(range(low, mid)):
        sum_value += array[i]
        if sum_value > left_sum:
            left_sum = sum_value
            max_left_index = i

    sum_value = 0
    for i in range(mid, high):
        sum_value += array[i]
        if sum_value > right_sum:
            right_sum = sum_value
            max_right_index = i

    print(right_sum + left_sum)
    return SearchResult(
        left_index=max_left_index,
        right_index=max_right_index,
        max_sum=right_sum + left_sum,
    )


def find_max_subarray(array, low=None, high=None):
    if not array:
        return SearchResult(left_index=0, right_index=0, max_sum=0)

    if low is None:
        low = 0
    if high is None:
        high = len(array)

    print(low, high)
    if high - low == 1:
        return SearchResult(left_index=low, right_index=high, max_sum=array[low])

    mid = (low + high) // 2

    left_result = find_max_subarray(array, low, mid)
    right_result = find_max_subarray(array, mid, high)
    cross_result = find_max_corssing(array, low, mid, high)

    return max(left_result, right_result, cross_result, key=lambda x: x.max_sum)
