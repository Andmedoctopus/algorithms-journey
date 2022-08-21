import operator
from typing import List


def eval_rpn(tokens: List[str]):
    operations_map = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": lambda a, b: (int(a / b)),
    }

    digit_stack = []
    for token in tokens:
        if token in operations_map:
            b = digit_stack.pop()
            a = digit_stack.pop()
            result = operations_map[token](a, b)
            digit_stack.append(result)
        else:
            digit_stack.append(int(token))

    return digit_stack.pop()
