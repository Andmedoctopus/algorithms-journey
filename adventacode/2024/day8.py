"""
--- Day 8: Resonant Collinearity ---

949 -- to low
"""
from copy import deepcopy
from dataclasses import dataclass
from itertools import permutations
from collections import defaultdict
from pprint import pformat
import logging
from common import get_input_data

logging.basicConfig(handlers=[logging.FileHandler("day8.log"), logging.StreamHandler()])
log = logging.getLogger(__name__)


@dataclass(frozen=True)
class Coordinate:
    x: int
    y: int

    def __add__(self, value: "Coordinate") -> "Coordinate":
        if not isinstance(value, Coordinate):
            raise ValueError("Can't work with non coordinate")
        return Coordinate(self.x + value.x, self.y + value.y)

    def __sub__(self, value: "Coordinate") -> "Coordinate":
        if not isinstance(value, Coordinate):
            raise ValueError("Can't work with non coordinate")
        return Coordinate(self.x - value.x, self.y - value.y)

    def abs(self):
        return Coordinate(abs(self.x), abs(self.y))

    def inv(self):
        return Coordinate(-self.x, -self.y)


def get_example_1_data():
    return """
..........
..........
..........
....a.....
........a.
.....a....
..........
..........
..........
..........
    """.strip()


def get_example_2_data():
    return """
............
........0...
.....0......
.......0....
....0.......
......A.....
............
............
........A...
.........A..
............
............
    """.strip()

def get_example_3_data():
    return """
T.........
...T......
.T........
..........
..........
..........
..........
..........
..........
..........
    """.strip()

def get_example_4_data():
    return """
............
........0...
.....0......
.......0....
....0.......
......A.....
............
............
........A...
.........A..
............
............
    """.strip()

def show_map(data: list[list[str]]):
    # log.debug("\n" + pformat(data))
    log.debug("\n" + "\n".join("".join(row) for row in data))


def convert_to_array(data: str) -> list[list[str]]:
    return [list(i) for i in data.split()]


def get_all_nodes(data: list[list[str]]) -> dict[str, list[Coordinate]]:
    nodes = defaultdict(list)
    for i, row in enumerate(data):
        for j, value in enumerate(row):
            if value != ".":
                nodes[value].append(Coordinate(i, j))
    return nodes


def out_of_field(node: Coordinate, width: int, height: int) -> bool:
    if 0 > node.x or node.x >= width or 0 > node.y or node.y >= height:
        return True
    return False


def part1():
    data = get_input_data("day8.txt")
    data = get_example_2_data()
    data = convert_to_array(data)

    nodes = get_all_nodes(data)

    width = len(data)
    height = len(data[0])

    processed = set()
    antena_map = deepcopy(data)
    only_antinodes_map = deepcopy(data)
    located_antinodes = set()
    for node, coordinates in nodes.items():
        for from_node, to_node in permutations(coordinates, 2):
            if (from_node, to_node) in processed:
                log.debug("Skipping nodes: %s %s", from_node, to_node)
                continue

            log.debug("From node: %s", from_node)
            log.debug("To node: %s", to_node)
            delta = from_node - to_node
            antinodes = [from_node + delta, to_node + delta.inv()]

            for antinode in antinodes:
                is_out_of_field = out_of_field(antinode, width, height)

                log.debug("Possible antinode: %s", antinode)
                log.debug("Is antinode out of field: %r", is_out_of_field)

                if not is_out_of_field:
                    log.debug("Antinode value: %s", data[antinode.x][antinode.y])

                if (
                    not is_out_of_field
                    and data[antinode.x][antinode.y] != node
                    and antinode not in located_antinodes
                ):
                    if antena_map[antinode.x][antinode.y] == ".":
                        antena_map[antinode.x][antinode.y] = "#"
                        only_antinodes_map[antinode.x][antinode.y] = "#"
                    else:
                        antena_map[antinode.x][antinode.y] = chr(
                            ord(antena_map[antinode.x][antinode.y]) + 1
                        )

                    located_antinodes.add(antinode)
                processed = processed.union(
                    {(from_node, to_node), (to_node, from_node)}
                )
                log.debug("Processed %s", processed)

    show_map(antena_map)
    show_map(only_antinodes_map)
    log.info("Part 1 result: %d", len(located_antinodes))


def part2():
    data = get_input_data("day8.txt")
    data = get_example_4_data()
    data = convert_to_array(data)

    nodes = get_all_nodes(data)

    width = len(data)
    height = len(data[0])

    result = 0
    processed = set()
    antena_map = deepcopy(data)
    only_antinodes_map = deepcopy(data)
    located_antinodes = set()
    for _, coordinates in nodes.items():
        for from_node, to_node in permutations(coordinates, 2):
            if (from_node, to_node) in processed:
                log.debug("Skipping nodes: %s %s", from_node, to_node)
                continue

            log.debug("From node: %s", from_node)
            log.debug("To node: %s", to_node)
            delta = from_node - to_node
            antinodes = []

            non_inv = from_node + delta
            while not out_of_field(non_inv, width, height):
                log.debug("Adding non inv antinode %s", non_inv)
                antinodes.append(non_inv)
                non_inv = non_inv + delta

            inv = from_node + delta
            while not out_of_field(inv, width, height):
                log.debug("Adding inv antinode %s", inv)
                antinodes.append(inv)
                inv = inv + delta.inv()

            for antinode in antinodes:
                is_out_of_field = out_of_field(antinode, width, height)

                log.debug("Possible antinode: %s", antinode)
                log.debug("Is antinode out of field: %r", is_out_of_field)

                if not is_out_of_field:
                    log.debug("Antinode value: %s", data[antinode.x][antinode.y])

                if (
                    not is_out_of_field
                    and antinode not in located_antinodes
                ):
                    if antena_map[antinode.x][antinode.y] == ".":
                        antena_map[antinode.x][antinode.y] = "#"
                        only_antinodes_map[antinode.x][antinode.y] = "#"
                    else:
                        antena_map[antinode.x][antinode.y] = chr(
                            ord(antena_map[antinode.x][antinode.y]) + 1
                        )

                    located_antinodes.add(antinode)
                    result += 1
                processed = processed.union(
                    {(from_node, to_node), (to_node, from_node)}
                )
                log.debug("Processed %s", processed)

    show_map(antena_map)
    show_map(only_antinodes_map)
    log.info("Part 2 result: %d", result)

def main():
    log.setLevel(logging.DEBUG)
    part1()
    part2()


if __name__ == "__main__":
    main()
