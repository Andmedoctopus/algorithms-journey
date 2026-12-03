"""
--- Day 7: Bridge Repair ---

28524075239 -- too low
303876485655
"""

import logging
from dataclasses import dataclass
from itertools import product

logging.basicConfig(handlers=[logging.FileHandler("day7.log"), logging.StreamHandler()])
log = logging.getLogger(__name__)


@dataclass
class Equation:
    expect: int
    nums: list[int]


def get_input_data():
    with open("day7.txt") as f:
        return f.read()


def get_example_data():
    return """190: 10 19
3267: 81 40 27
83: 17 5
156: 15 6
7290: 6 8 6 15
161011: 16 10 13
192: 17 8 14
21037: 9 7 18 13
292: 11 6 16 20
"""


def part1():
    data = get_input_data()
    # data = get_example_data()

    equations = []
    for line in data.strip().split("\n"):
        left, right = line.split(":")
        equations.append(
            Equation(expect=int(left), nums=[int(num) for num in right.split()])
        )

    result = 0
    for equation in equations:
        for signs in product(
            *[["+", "*", "||"] for _ in range(len(equation.nums) - 1)]
        ):
            prev = equation.nums[0]
            full_expression = str(equation.nums[0])
            for i, sign in enumerate(signs, 1):
                expression = f"{prev} {sign} {equation.nums[i]}"
                match sign:
                    case "+":
                        prev = prev + equation.nums[i]
                    case "*":
                        prev = prev * equation.nums[i]
                    case "||":
                        prev = int(str(prev) + str(equation.nums[i]))
                log.debug("Expression: %s", expression)
                log.debug("Expression result: %d", prev)
                full_expression += f" {sign} {equation.nums[i]}"

            log.debug("Full expression %s", full_expression)
            if equation.expect == prev:
                log.debug("Valid expression %s = %d", full_expression, equation.expect)
                result += prev
                break

    log.info(f"Part 1 Answer: {result}")


def main():
    # log.setLevel(logging.DEBUG)
    log.setLevel(logging.INFO)
    part1()


if __name__ == "__main__":
    main()
