def path_with_mem(n: int, m: int, mem: list):
    if n < 0 or m < 0:
        return 0

    if n == 1 and m == 1:
        return 1

    if not mem[n][m]:
        mem[n][m] = path_with_mem(n - 1, m, mem) + path_with_mem(n, m - 1, mem)

    return mem[n][m]


def paths(n: int, m: int):
    return path_with_mem(n, m, [[0 for _ in range(m + 1)] for _ in range(n + 1)])
