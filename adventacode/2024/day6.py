"""
--- Day 6: Guard Gallivant ---

5176 -- too low
"""
from pprint import pformat, pprint
from copy import deepcopy
import logging

logging.basicConfig()
log = logging.getLogger(__name__)

SHOW_MAP = False

def write_map_to_file(data):
     with open('map.txt', 'w') as f:
         f.write('\n'.join(''.join(row) for row in data))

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
    with open('day6.txt') as f:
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



def find_exit(data):
    pointer = None
    direction = "top"
    for i, row in enumerate(data):
        for j, value in enumerate(row):
            if value == "^":
                pointer = [i, j]
                break
        if pointer is not None:
            break

    if pointer is None:
        raise ValueError("Can't find pointer on the map")

    path_matched = {}
    loop = False
    i, j = pointer
    tries = 0
    while True:
        tries += 1
        if tries > 150_000:
            write_map_to_file(data)
            raise ValueError

        data[i][j] = "X"
        path_lenght = get_path_in_front(data, direction, (i, j))
        log.debug("Path info")
        log.debug(path_lenght)
        log.debug(path_matched)
        if path_lenght > 1:
            path = path_matched.get(direction, 0)
            if path == path_lenght:
                log.debug("Detected a Loop")
                loop = True
                break
            if path_lenght > path:
                path_matched[direction] = path_lenght

        log.debug("direction %s", direction)
        log.debug("position %d %d", i, j)
        if SHOW_MAP:
            log.debug("\n" + pformat(data))
        match direction:
            case "bottom":
                if i + 1 == len(data):
                    break
                if data[i + 1][j] == "#":
                    direction = turn_right(direction)
                else:
                    i += 1
            case "top":
                if i - 1 < 0:
                    break
                if data[i - 1][j] == "#":
                    direction = turn_right(direction)
                else:
                    i -= 1
            case "right":
                if j + 1 == len(data[0]):
                    break
                if data[i][j + 1] == "#":
                    direction = turn_right(direction)
                else:
                    j += 1
            case "left":
                if j - 1 < 0:
                    break
                if data[i][j - 1] == "#":
                    direction = turn_right(direction)
                else:
                    j -= 1
    return data, loop

def part1():
    data = get_input_data()
    data = convert_to_array(data)
    data, _ = find_exit(data)

    if SHOW_MAP:
        log.debug("\n" + pformat(data))
    result = sum(1 for row in data for i in row if i == "X")
    log.info(f"Part 1 Answer: {result}")


def part2():
    data = get_example_data()
    data = get_input_data()
    data = convert_to_array(data)
    virgin_data = deepcopy(data)
    loops = 0

    for i in range(len(data)):
        for j in range(len(data[0])):
            data = deepcopy(virgin_data)
            if data[i][j] in ["#", "^"]:
                continue

            data[i][j] = "#"

            _, loop = find_exit(data)
            if loop:
                loops += 1
    log.info("Part 2 Answer: %d", loops)



def main():
    log.setLevel(logging.DEBUG)
    #part1()
    part2()


if __name__ == "__main__":
    main()
