# https://leetcode.com/problems/shortest-distance-after-road-addition-queries-i/description

from collections import deque


def get_shortest_path(n, graph):
    seen = set([0])
    q = deque()
    q.append((0, 0))

    while q:
        to_visit, lenght = q.popleft()
        if to_visit == n - 1:
            return lenght

        for neighbour in graph[to_visit]:
            if neighbour not in seen:
                q.append((neighbour, lenght + 1))
                seen.add(neighbour)


def shortest_distance_after_queries(n: int, queries: list[list[int]]) -> list[int]:
    graph = [[i + 1] for i in range(n)]

    result = []
    for source, destination in queries:
        graph[source].append(destination)
        result.append(get_shortest_path(n, graph))

    return result
