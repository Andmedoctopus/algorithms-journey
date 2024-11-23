# https://leetcode.com/problems/reverse-integer/description/

maximum = 2**31 - 1


def reverse_int_with_math(x: int) -> int:
    negative = False
    result = 0
    if x < 0:
        negative = True
        x *= -1

    while x != 0:
        reminder = x % 10
        result = reminder + result * 10
        x = x // 10

    if result > maximum:
        return 0
    if negative:
        result *= -1
    return result


def reverse_int_with_str(x: int) -> int:
    result = int(str(x)[::-1].replace("-", ""))
    if x < 0:
        result *= -1
    if result > maximum or result < -maximum:
        return 0
    return result
