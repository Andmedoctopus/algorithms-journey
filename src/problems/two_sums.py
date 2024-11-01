# https://leetcode.com/problems/two-sum/

from collections import defaultdict
def two_sum(nums: list[int], target: int) -> list[int]:
    return faster_solution_two_sum(nums, target)

def simple_solution_two_sum(nums: list[int], target: int) -> list[int]:
    for left_index, left_num in enumerate(nums):
        for right_index, right_num in enumerate(nums[left_index + 1:], left_index + 1):
            if left_num + right_num == target:
                return [left_index, right_index]
    raise ValueError

def faster_solution_two_sum(nums: list[int], target: int) -> list[int]:
    '''
        2,5,6,7,11,15

    '''

    hash_map = defaultdict(list)
    for index, num in enumerate(nums):
        hash_map[num].append(index)

    for index, num in enumerate(nums):
        target_list = hash_map[target - num]

        for i in target_list:
            if i != index:
                return [index, i]

    raise ValueError


