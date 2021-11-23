import math


def get_left_index(i):
    return 2 * i + 1


def get_right_index(i):
    return get_left_index(i) + 1


def max_heapify(array, i, heap_size):
    left_index = get_left_index(i)
    right_index = get_right_index(i)
    largest = i

    if left_index < heap_size and array[left_index] > array[i]:
        largest = left_index

    if right_index < heap_size and array[right_index] > array[largest]:
        largest = right_index

    if largest != i:
        print(
            f"{array[right_index]}({right_index=}), {array[left_index]}({left_index=}), {heap_size=}"
        )
        print(f"swap {array[i]}({i}), {array[largest]}({largest})")
        array[i], array[largest] = array[largest], array[i]
        max_heapify(array, largest, heap_size)


def build_max_heap(array):
    array_size = len(array)
    for i in range(array_size // 2 - 1, -1, -1):
        max_heapify(array, i, heap_size=array_size)


def print_subtree(array):
    n = len(array) * 2 // 2
    prev_level = -1
    for index, val in enumerate(array):
        current_level = int(math.log2(index + 1))
        if prev_level != current_level:
            prev_level = current_level
            n = n // 2 + 1
            print("\n")
        value_str = f"{val}({index}"
        shift = "\t" * n
        print(f"{shift}{value_str})", end="")
    print()


def heap_sort(array):
    build_max_heap(array)
    print_subtree(array)
    for i in range(len(array) - 1, 0, -1):
        array[i], array[0] = array[0], array[i]
        print(f"after swap {array[i], array[0]}")
        print_subtree(array)
        max_heapify(array, 0, heap_size=i)
        print(f"after heapify")
        print_subtree(array)
