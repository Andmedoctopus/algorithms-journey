"""
--- Day 3: Mull It Over ---


61636489 -- too high
56275602
"""

import re


def input_memory():
    with open("day3.txt") as f:
        return "".join(f.readlines())


def example_memory():
    return "xmul(2,4)&mul[3,7]!^don't()_mul(5,5)+mul(32,64](mul(11,8)undo()?mul(8,5))"


def mul(x, y):
    return x * y


def part2():
    regex = re.compile(r"(mul\(\d{1,3},\d{1,3}\))|(don\'t\(\))|(do\(\))")
    memory = input_memory()
    result = 0
    instructions = regex.findall(memory)
    enabled = True
    for intraction in instructions:
        if intraction[0]:
            if enabled:
                result += eval(intraction[0])

        if intraction[1]:
            enabled = False

        if intraction[2]:
            enabled = True

    print(result)


def part1():
    regex = re.compile(r"mul\(\d{1,3},\d{1,3}\)")
    memory = input_memory()
    result = 0
    muls = regex.findall(memory)
    result += sum(eval(i) for i in muls)
    print(result)


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
