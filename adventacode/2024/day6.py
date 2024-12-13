"""
--- Day 6: Guard Gallivant ---

5176 -- too low
"""
from pprint import pformat
import logging

logging.basicConfig()
log = logging.getLogger(__name__)

SHOW_MAP = False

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


def part1():
    data = get_input_data()
    data = convert_to_array(data)

    pointer = None
    direction = "top"
    for i, row in enumerate(data):
        for j, value in enumerate(row):
            if value == "^":
                pointer = [i, j]
                break

    if pointer is None:
        raise ValueError("Can't find pointer on the map")

    i, j = pointer
    while True:
        data[i][j] = "X"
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

    if SHOW_MAP:
        log.debug("\n" + pformat(data))
    with open('map.txt', 'w') as f:
        f.write('\n'.join(''.join(row) for row in data))
    result = sum(1 for row in data for i in row if i == "X")
    log.info(f"Part 1 Answer: {result}")


def try_to_find_loop(data):
    pass

def part2():
    data = get_example_data()
    data = convert_to_array(data)
    for i in range(len(data)):
        for j in range(len(data[0])):
            value = data[i][j]
            if value == "#":
                continue



            data[i][j] = value



def main():
    log.setLevel(logging.INFO)
    part1()


if __name__ == "__main__":
    main()
