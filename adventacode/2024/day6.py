"""
--- Day 6: Guard Gallivant ---

5176 -- too low

part 2
1690 -- too high
1686
"""
import os
from multiprocessing import Pool, cpu_count
from pprint import pformat, pprint
from copy import deepcopy
import logging

logging.basicConfig()
log = logging.getLogger(__name__)

SHOW_MAP = False


def write_map_to_file(data):
    with open("map.txt", "w") as f:
        f.write("\n".join("".join(row) for row in data))


def get_example_data():
    return """....#.....
.........#
..........
..#.......
.......#..
..........
.#..^.....
........#.
#.........
......#...
"""


def get_input_data():
    with open("day6.txt") as f:
        return f.read()


def convert_to_array(data: str) -> list[list[str]]:
    return [[i for i in row] for row in data.split()]


def turn_right(direction):
    flow = ["top", "right", "bottom", "left"]
    return flow[(flow.index(direction) + 1) % len(flow)]


def get_path_in_front(data, direction, current_position):
    i, j = current_position

    lenght = 0
    while data[i][j] == "X":
        lenght += 1
        match direction:
            case "top":
                i -= 1
            case "bottom":
                i += 1
            case "left":
                j -= 1
            case "right":
                j += 1
        try:
            next_point = data[i][j]
        except IndexError:
            next_point = None

        if next_point == "#":
            break

        if next_point is None or next_point == ".":
            lenght = 0
            break

    return lenght


def find_pointer(data):
    for i, row in enumerate(data):
        for j, value in enumerate(row):
            if value == "^":
                return [i, j]
    raise ValueError("Can't find pointer on the map")


def find_exit(data, pointer=None, mark_passed=False):
    direction = "top"
    if pointer is None:
        pointer = find_pointer(data)

    visited = [[0 for _ in row] for row in data]
    loop = False
    i, j = pointer
    last_opstacles = [None, None]
    while True:
        if mark_passed:
            data[i][j] = "X"
        ops_i, ops_j = last_opstacles
        if (ops_i is not None and ops_j is not None) and visited[ops_i][ops_j] > 4:
            loop = True
            break
        log.debug("direction %s", direction)
        log.debug("position %d %d", i, j)
        log.debug(data[i][j])
        if SHOW_MAP:
            log.debug("\n" + pformat(data))
        match direction:
            case "bottom":
                if i + 1 == len(data):
                    break
                if data[i + 1][j] == "#":
                    last_opstacles = [i + 1, j]
                    direction = turn_right(direction)
                    visited[i + 1][j] += 1
                else:
                    i += 1
            case "top":
                if i - 1 < 0:
                    break
                if data[i - 1][j] == "#":
                    last_opstacles = [i - 1, j]
                    direction = turn_right(direction)
                    visited[i - 1][j] += 1
                else:
                    i -= 1
            case "right":
                if j + 1 == len(data[0]):
                    break
                if data[i][j + 1] == "#":
                    last_opstacles = [i, j + 1]
                    direction = turn_right(direction)
                    visited[i][j + 1] += 1
                else:
                    j += 1
            case "left":
                if j - 1 < 0:
                    break
                if data[i][j - 1] == "#":
                    last_opstacles = [i, j - 1]
                    direction = turn_right(direction)
                    visited[i][j - 1] += 1
                else:
                    j -= 1
    return data, loop


def part1():
    data = get_input_data()
    data = convert_to_array(data)
    data, _ = find_exit(data, mark_passed=True)

    if SHOW_MAP:
        log.debug("\n" + pformat(data))
    result = sum(1 for row in data for i in row if i == "X")
    log.info(f"Part 1 Answer: {result}")


def check_if_has_loop(data, pointer=None) -> bool:
    return find_exit(data, pointer)[1]


def generate_possible_map(data):
    virgin_data = deepcopy(data)
    for i in range(len(data)):
        for j in range(len(data[0])):
            data = deepcopy(virgin_data)
            if data[i][j] in ["#", "^"]:
                continue
            data[i][j] = "#"

            yield data


def one_cpu_solution():
    data = get_input_data()
    data = convert_to_array(data)

    pointer = find_pointer(data)
    loops = 0
    for i in range(len(data)):
        for j in range(len(data[0])):
            if data[i][j] in ["#", "^"]:
                continue
            data[i][j] = "#"

            if check_if_has_loop(data, pointer):
                loops += 1
            data[i][j] = "."

    log.info("Part 2 Answer: %d", loops)

def part2():
    data = get_input_data()
    data = convert_to_array(data)

    with Pool(processes=cpu_count()) as cpu_pool:
        loops = sum(
            cpu_pool.imap_unordered(check_if_has_loop, generate_possible_map(data))
        )

    log.info("Part 2 Answer: %d", loops)


def main():
    log.setLevel(logging.INFO)
    part1()
    # part2()
    one_cpu_solution()


if __name__ == "__main__":
    main()
