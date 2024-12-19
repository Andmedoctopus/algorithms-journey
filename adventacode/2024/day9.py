"""
--- Day 9: Disk Fragmenter ---

949 -- to low
"""

import logging

from common import get_input_data

logging.basicConfig(handlers=[logging.FileHandler("day8.log"), logging.StreamHandler()])
log = logging.getLogger(__name__)

def get_example_data():
    return """
2333133121414131402
    """

def convert_to_blocks(data):
    blocks = []
    for i, amount in enumerate(data):
        amount = int(amount)
        if i % 2 == 0:
            blocks.extend(i // 2 for _ in range(amount))
        else:
            blocks.extend(None for _ in range(amount))
    return blocks

def get_leftmost_value_index(data):
    for i in range(len(data) - 1, -1, -1):
        if data[i] is not None:
            return i
    raise ValueError("Data doesn't have non empty values")

def compress(blocks):
    memory = list(blocks)

    i = memory.index(None)
    j = get_leftmost_value_index(memory)
    while i < j:
        memory[i], memory[j] = memory[j], memory[i]
        log.debug("Memory: %s", convert_to_string(memory))
        log.info("i, j: %d, %d", i, j)
        log.debug("v[i], v[j]: %s, %s", memory[i], memory[j])
        i = memory.index(None)
        j = get_leftmost_value_index(memory)

    return memory


def calculate_checksum(data):
    checksum = 0
    for i, value in enumerate(data):
        if value is None:
            return checksum
        checksum = checksum + i * int(value)
    return checksum

def convert_to_string(data):
    return ''.join(str(i) if i is not None else "." for i in data)

def part1():
    data = get_example_data()
    data = get_input_data("day9.txt")
    data = data.strip()

    blocks =  convert_to_blocks(data)
    log.debug("Raw blocks: %s", blocks)
    log.debug("Blocks: %s", convert_to_string(blocks))
    compressed = compress(blocks)
    log.debug("Raw compressed: %s", convert_to_string(compressed))
    log.debug("Compressed: %s", convert_to_string(compressed))
    checksum = calculate_checksum(compressed)

    log.info("Part 1 answer: %d", checksum)


def main():
    log.setLevel(logging.INFO)
    part1()

if __name__ == '__main__':
    main()
