def max_ints_from_range(banned: list[int], n: int, maxSum: int) -> int:
    banned_set = set(banned)
    limit = 0
    total = 0
    for i in range(1, n + 1):
        if i > maxSum:
            break
        if i not in banned_set and limit + i <= maxSum:
            total += 1
            limit += i
    return total
