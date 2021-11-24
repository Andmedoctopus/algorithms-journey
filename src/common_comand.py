import math


def swap_values(array, i, j):
    array[i], array[j] = array[j], array[i]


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
