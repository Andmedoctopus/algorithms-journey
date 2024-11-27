# https://leetcode.com/problems/shortest-distance-after-road-addition-queries-i/description


def count_step(from_point, path_map, n):
    point = from_point
    steps = 0
    while point != n - 1:
        all_points = path_map[point]
        if len(all_points) > 1:
            possible_steps = [
                (possible_point, count_step(possible_point, path_map, n) + 1)
                for possible_point in all_points
            ]
            point, need_steps = min(possible_steps, key=lambda x: x[1])
            steps += need_steps
            break

        steps += 1
        point = all_points[0]
    return steps


def shortest_distance_after_queries(n: int, queries: list[list[int]]) -> list[int]:
    path_map = {i: [i + 1] if i != n - 1 else [] for i in range(n)}
    result = []
    for from_point, to_point in queries:
        path_map[from_point].append(to_point)
        result.append(count_step(0, path_map, n))

    return result
