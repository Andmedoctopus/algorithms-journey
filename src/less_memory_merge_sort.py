from copy import copy


def merge(array, begin, mid, end):
    left_index = right_index = 0

    left = array[begin:mid]
    right = array[mid:end]
    left.append(float("inf"))
    right.append(float("inf"))

    for general_index in range(begin, end):
        if left[left_index] < right[right_index]:
            array[general_index] = left[left_index]
            left_index += 1
        else:
            array[general_index] = right[right_index]
            right_index += 1


def merge_sort(array, begin=0, end=None):
    if end is None:
        end = len(array)

    if end - begin > 1:
        mid = (end + begin) // 2
        merge_sort(array, begin, mid)
        merge_sort(array, mid, end)
        merge(array, begin, mid, end)
