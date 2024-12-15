"""
--- Day 7: Bridge Repair ---

28524075239 -- too low
"""
import logging
from dataclasses import dataclass
from itertools import product

logging.basicConfig()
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

    equations = []
    for line in data.strip().split("\n"):
        left, right = line.split(":")
        equations.append(Equation(expect=int(left), nums=[int(num) for num in right.split()]))

    result = 0
    for equation in equations:
        for signs in product(*[['+', '*'] for _ in range(len(equation.nums) - 1)]):
            check = []
            for i, sign in enumerate(signs):
                check.extend([equation.nums[i], sign])
                if i == len(signs) - 1:
                    check.append(equation.nums[-1])
            log.debug("Expression check: %s", check)
            expression = ' '.join(str(i) for i in check)
            expression_res = eval(expression)
            log.debug("Expression: %s = %d", expression, expression_res)
            if equation.expect == expression_res:
                log.debug("Valid Expression: %s", expression)
                result += expression_res

    log.info(f"Part 1 Answer: {result}")

def main():
    log.setLevel(logging.INFO)
    part1()


if __name__ == "__main__":
    main()
