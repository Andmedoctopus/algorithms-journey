"""
--- Day 1: Historian Hysteria ---
"""


def main():
    with open("day1.txt") as f:
        arr1, arr2 = zip(*((int(j) for j in i.split()) for i in f.readlines()))

    arr1 = sorted(arr1)
    arr2 = sorted(arr2)
    result = sum(abs(i - j) for i, j in zip(arr1, arr2))
    print(result)


if __name__ == "__main__":
    main()
