from collections import Counter
from functools import reduce


def get_data(filename):
    with open(filename) as f:
        result = [int(i.strip()) for i in f]
    return result


def main():
    data = get_data("input.txt")
    counter = Counter(data)
    sorted_data = sorted(counter.items(), key=lambda x: x[1], reverse=False)
    top = []
    for i, v in enumerate(sorted_data):
        if i == 3:
            break
        top.append(v[0])
    print(top)

    result = reduce(lambda x, y: x * y, top, 1)

    print(result)


if __name__ == "__main__":
    main()
