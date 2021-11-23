from typing import List
import operator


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
            print(f"execute {a} {token} {b} = {result}")
            digit_stack.append(result)
        else:
            print(f"add to stack {token}")
            digit_stack.append(int(token))
        print(digit_stack)

    return digit_stack.pop()
