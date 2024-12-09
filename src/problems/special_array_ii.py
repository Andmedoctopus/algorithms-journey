"""
https://leetcode.com/problems/special-array-ii/description
3152. Special Array II
"""


def is_array_special(nums: list[int], queries: list[list[int]]) -> list[bool]:
    specials = [0]
    for i in range(len(nums) - 1):
        non_special_quantity = specials[i]
        if nums[i] % 2 == nums[i + 1] % 2:
            non_special_quantity += 1
        specials.append(non_special_quantity)

    return [specials[q_to] == specials[q_from] for q_from, q_to in queries]
