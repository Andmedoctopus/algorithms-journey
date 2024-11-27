# https://leetcode.com/problems/find-champion-ii/


def find_champion_ii(n: int, edges: list[list[int]]) -> int:
    if n == 1:
        return 0
    if not edges:
        return -1

    strong = set()
    weak = set()
    seen = set()
    for stronger, weaker in edges:
        seen = seen.union({stronger, weaker})
        strong.add(stronger)
        weak.add(weaker)

    champion = strong - weak
    if n > len(seen) or len(champion) > 1:
        return -1
    return champion.pop()
