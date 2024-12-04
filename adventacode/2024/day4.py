import re

regex = re.compile("XMAS")


def get_data():
    with open("day4.txt") as f:
        return f.readlines()


def get_example_data() -> list[str]:
    return """
MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX
    """.split()


def highlighted_example_data() -> list[str]:
    return """
mmmsXXMASm
mSAMXMsmsa
amxsxmAamm
msamasmSmX
XMASAMXaMm
xxammxxAma
smsmsaSxss
saxamasaaa
mammmxmmmm
mxmxaXMASx
    """.split()


def mini_example():
    return """
..X...
.SAMX.
.A..A.
XMAS.S
.X....
    """.split()


def conunt_in_line(line):
    return len(regex.findall(line))


def letter_exits(letter, matrix, i, j) -> bool:
    try:
        return matrix[i][j] == letter
    except IndexError:
        return False


def count_diagonal(matrix):
    total = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if all(
                letter_exits(letter, matrix, i + gap, j + gap)
                for gap, letter in enumerate("XMAS")
            ):
                total += 1

    return total


def count_vertical(matrix):
    total = 0

    for j in range(len(matrix[0])):
        line = "".join(matrix[i][j] for i in range(len(matrix)))
        total += len(regex.findall(line))

    return total


def part1():
    data = get_data()
    total = 0
    inverted_matrix = data[::-1]

    total += sum(conunt_in_line(line) for line in data)
    print("Found in line: ", total)
    total += sum(conunt_in_line(line[::-1]) for line in data)
    print("Found in backline: ", total)
    total += count_diagonal(data)
    print("Found in diagonal: ", total)
    total += count_diagonal([i[::-1] for i in data])
    print("Found in inverted diagonal: ", total)
    total += count_diagonal(inverted_matrix)
    print("Found in inverted matrix diagonal: ", total)
    total += count_diagonal([i[::-1] for i in inverted_matrix])
    print("Found in inverted matrix inverted diagonal: ", total)
    total += count_vertical(data)
    print("Found in vertical: ", total)
    total += count_vertical(inverted_matrix)
    print(f"Part 1 Answer: {total}")


def main():
    part1()


if __name__ == "__main__":
    main()
