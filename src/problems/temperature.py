"""
Solution to problem "Daily Temperatures"
https://leetcode.com/problems/daily-temperatures/
"""
from typing import List
from dataclasses import dataclass


@dataclass
class Day:
    index: int
    value: int


def temperature(days: int):
    stack: List[Day] = []

    days_count = len(days)
    result = [0 for _ in range(days_count)]

    for i in reversed(range(days_count)):
        while stack and stack[-1].value <= days[i]:
            stack.pop()

        if stack:
            result[i] = stack[-1].index - i

        stack.append(Day(value=days[i], index=i))

    return result
