import re

regex = re.compile("XMAS")


def get_data():
    with open("day4.txt") as f:
        return f.readlines()


def get_example_data_part1() -> list[str]:
    return [
        "MMMSXXMASM",
        "MSAMXMSMSA",
        "AMXSXMAAMM",
        "MSAMASMSMX",
        "XMASAMXAMM",
        "XXAMMXXAMA",
        "SMSMSASXSS",
        "SAXAMASAAA",
        "MAMMMXMMMM",
        "MXMXAXMASX",
    ]


def get_example_data_part2() -> list[str]:
    return [
        ".M.S......",
        "..A..MSMS.",
        ".M.S.MAA..",
        "..A.ASMSM.",
        ".M.S.M....",
        "..........",
        "S.S.S.S.S.",
        ".A.A.A.A..",
        "M.M.M.M.M.",
        "..........",
    ]


def highlighted_example_data() -> list[str]:
    return [
        "mmmsXXMASm",
        "mSAMXMsmsa",
        "amxsxmAamm",
        "msamasmSmX",
        "XMASAMXaMm",
        "xxammxxAma",
        "smsmsaSxss",
        "saxamasaaa",
        "mammmxmmmm",
        "mxmxaXMASx",
    ]


def mini_example_part1():
    return ["..X...", ".SAMX.", ".A..A.", "XMAS.S", ".X...."]


def mini_example_part2():
    return ["M.S.M.M.S.M.S.S", ".A...A...A...A.", "M.S.S.S.S.M.M.M"]


def conunt_in_line(line):
    return len(regex.findall(line))


def does_letter_exist(letter: str, matrix: list[list[str]], i: int, j: int) -> bool:
    try:
        return matrix[i][j] == letter
    except IndexError:
        return False


def count_diagonal(matrix):
    total = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if all(
                does_letter_exist(letter, matrix, i + gap, j + gap)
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
    data = get_example_data_part1()
    total = 0
    inverted_matrix = data[::-1]

    total += sum(conunt_in_line(line) for line in data)
    total += sum(conunt_in_line(line[::-1]) for line in data)
    total += count_diagonal(data)
    total += count_diagonal([i[::-1] for i in data])
    total += count_diagonal(inverted_matrix)
    total += count_diagonal([i[::-1] for i in inverted_matrix])
    total += count_vertical(data)
    total += count_vertical(inverted_matrix)
    print(f"Part 1 Answer: {total}")


def search_X_MAS(matrix):
    total = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            diagonal = []
            inverse_diagonal = []
            for word in ("MAS", "SAM"):
                diagonal.append(
                    all(
                        does_letter_exist(letter, matrix, i + gap, j + gap)
                        for gap, letter in enumerate(word)
                    )
                )
                inverse_diagonal.append(
                    all(
                        does_letter_exist(letter, matrix, i + i_shift, j + j_shift)
                        for letter, i_shift, j_shift in zip(
                            word, range(3), range(2, -1, -1)
                        )
                    )
                )

            if any(diagonal) and any(inverse_diagonal):
                total += 1
    return total


def part2():
    data = get_data()
    total = search_X_MAS(data)
    print(f"Part 2 Answer: {total}")


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
