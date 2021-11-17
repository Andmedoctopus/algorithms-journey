from copy import copy

sort_mass = [5, 2, 4, 6, 1, 3]


def insert_sort(mass):
    mass = copy(mass)

    for j in range(1, len(mass)):
        val = mass[j]

        i = j - 1
        while i >= 0 and val < mass[i]:
            mass[i + 1] = mass[i]
            i -= 1
        mass[i + 1] = val

    return mass


result = insert_sort(sort_mass)
assert result == list(range(1, 7))
