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


def get_leftmost_value_index_with_lenght(data, start_from):
    value = None
    lenght = 0
    for i in range(start_from, -1, -1):
        if value is None:
            if data[i] is not None:
                value = data[i]
                lenght = 1
        else:
            if value != data[i]:
                return i + 1, lenght
            lenght += 1

    return None, None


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


def get_first_free_block(memory, min_len, idx_ceil):
    free_space_len = 0
    for i in range(len(memory)):
        if i >= idx_ceil:
            break
        if memory[i] is None:
            free_space_len += 1
        else:
            free_space_len = 0
        if free_space_len == min_len:
            return i - free_space_len + 1

    log.debug("Not enough space for %d", min_len)
    return None


def compress_pseudo_optimized(blocks):
    memory = list(blocks)

    value_left_idx = len(memory) - 1
    j, value_length = get_leftmost_value_index_with_lenght(memory, value_left_idx)
    if j is None:
        j = 0
    i = get_first_free_block(memory, value_length, j)
    while j != 0:
        log.debug(
            "Left most info: j=%d, lenght=%d, value=%s",
            j,
            value_length,
            "".join(str(v) for v in memory[j : j + value_length]),
        )
        if i is None:
            log.debug("No empty memory for this long value")
        else:
            log.debug(
                "Memory slot: i=%d, value=%s",
                i,
                "".join(
                    "." if v is None else str(v) for v in memory[i : i + value_length]
                ),
            )
        if i is not None:
            for free_i, value_j in zip(
                range(i, i + value_length), range(j + value_length - 1, j - 1, -1)
            ):
                log.debug("Swapping memory %d <-> %d", free_i, value_j)
                memory[free_i], memory[value_j] = memory[value_j], memory[free_i]
        log.debug("Memory: %s", convert_to_string(memory))
        log.info("i, j: %s, %d", i, j)

        j, value_length = get_leftmost_value_index_with_lenght(memory, j - 1)
        if j is None:
            break
        i = get_first_free_block(memory, value_length, j)

    return memory


def calculate_checksum(data):
    checksum = 0
    for i, value in enumerate(data):
        if value is not None:
            checksum = checksum + i * int(value)
    return checksum


def convert_to_string(data):
    return "".join(str(i) if i is not None else "." for i in data)


def part1():
    data = get_example_data()
    # data = get_input_data("day9.txt")
    data = data.strip()

    blocks = convert_to_blocks(data)
    log.debug("Raw blocks: %s", blocks)
    log.debug("Blocks: %s", convert_to_string(blocks))
    compressed = compress(blocks)
    log.debug("Raw compressed: %s", compressed)
    log.debug("Compressed: %s", convert_to_string(compressed))
    checksum = calculate_checksum(compressed)

    log.info("Part 1 answer: %d", checksum)


def part2():
    data = get_example_data()
    data = get_input_data("day9.txt")
    data = data.strip()

    blocks = convert_to_blocks(data)
    log.debug("Raw blocks: %s", blocks)
    log.debug("Blocks: %s", convert_to_string(blocks))
    compressed = compress_pseudo_optimized(blocks)
    log.debug("Raw compressed: %s", compressed)
    log.debug("Compressed: %s", convert_to_string(compressed))
    checksum = calculate_checksum(compressed)

    log.info("Part 2 answer: %d", checksum)


def main():
    log.setLevel(logging.INFO)
    part1()
    part2()


if __name__ == "__main__":
    main()
