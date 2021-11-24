from tasks.src.common_comand import swap_values, print_subtree


def get_left_index(i):
    return 2 * i + 1


def get_right_index(i):
    return get_left_index(i) + 1


def heapify(array, i, heap_size=None):
    if heap_size is None:
        heap_size = len(array)
    largest_value_index = i

    left_index, right_index = get_left_index(i), get_right_index(i)

    if left_index < heap_size and array[left_index] > array[largest_value_index]:
        largest_value_index = left_index

    if right_index < heap_size and array[right_index] > array[largest_value_index]:
        largest_value_index = right_index

    if largest_value_index != i:
        swap_values(array, i, largest_value_index)
        heapify(array, largest_value_index, heap_size)


def build_max_heap(array):
    for i in range(len(array) // 2, -1, -1):
        heapify(array, i)


def rebalance_heap(array):
    for i in range(len(array) - 1, 0, -1):
        swap_values(array, 0, i)
        heapify(array, 0, i)


def heap_sort(array):
    build_max_heap(array)
    rebalance_heap(array)

