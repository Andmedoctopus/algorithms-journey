from copy import copy


def select_sort(mass):
    mass = copy(mass)

    n = len(mass)
    for i in range(n - 1):
        min_val_index = i

        for j in range(i, n):
            if mass[j] < mass[min_val_index]:
                min_val_index = j
        mass[i], mass[min_val_index] = mass[min_val_index], mass[i]
    return mass
