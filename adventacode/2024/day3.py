"""
--- Day 3: Mull It Over ---
"""
import re

regex = re.compile(r"mul\(\d{1,3},\d{1,3}\)")


def input_memory():
    with open("day3.txt") as f:
        return f.readlines()


def mul(x, y):
    return x * y


def part1():
    memory = input_memory()
    result = 0
    for line in memory:
        muls = regex.findall(line)
        result += sum(eval(i) for i in muls)
    print(result)


def main():
    part1()


if __name__ == "__main__":
    main()
