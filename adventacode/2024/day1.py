"""
--- Day 1: Historian Hysteria ---
"""

from collections import Counter


def get_arrays():
    with open("day1.txt") as f:
        arr1, arr2 = zip(*((int(j) for j in i.split()) for i in f.readlines()))
    return arr1, arr2


def part2():
    arr1, arr2 = get_arrays()

    c = Counter(arr2)
    result = sum(i * c[i] for i in arr1)
    print(result)


def part1():
    arr1, arr2 = get_arrays()

    arr1 = sorted(arr1)
    arr2 = sorted(arr2)
    result = sum(abs(i - j) for i, j in zip(arr1, arr2))
    print(result)


if __name__ == "__main__":
    part2()
