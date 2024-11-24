# https://leetcode.com/problems/maximum-matrix-sum/description/


def max_matrix_sum(matrix: list[list[int]]) -> int:
    negative_quantity = result = 0
    min_value = float("Inf")
    for row in matrix:
        for value in row:
            min_value = min(abs(value), min_value)
            result += abs(value)
            if value < 0:
                negative_quantity += 1

    if negative_quantity % 2 == 1:
        return result - int(min_value) * 2
    return result
