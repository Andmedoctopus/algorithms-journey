from copy import copy

sort_mass = [5, 2, 4, 6, 1, 3]


def insert_sort(mass):
    mass = copy(mass)
    for main_index in range(1, len(mass)):
        insert_val = mass[main_index]

        shift_index = main_index - 1

        while shift_index >= 0 and mass[shift_index] > insert_val:
            """
            shift_index = 1
             0  1
            [5, 4]
             0  1
            [5, 5]
            """
            mass[shift_index + 1] = mass[shift_index]
            shift_index -= 1
        mass[shift_index + 1] = insert_val
    return mass


result = insert_sort(sort_mass)
assert result == list(range(1, 7))
