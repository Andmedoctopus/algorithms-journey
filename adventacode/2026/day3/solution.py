TREE = "#"
GROUND = "."


def get_data(filename) -> str:
    with open(filename) as f:
        result = [[i for i in line.strip()] for line in f]
    return result


def print_map(forest_map) -> None:
    print(">>>>")
    for line in forest_map:
        print(line)
    print(">>>>")


def find_all_squares(i, j, forest_map) -> int:
    squares = 0
    edge_i = i + 1
    edge_j = j + 1
    while edge_i != len(forest_map) and edge_j != len(forest_map[i]):
        print(f"{i=}, {j=}, {edge_i=}, {edge_j=}")
        print(
            forest_map[i][j],
            forest_map[i][edge_j],
            forest_map[edge_i][j],
            forest_map[edge_i][edge_j],
        )

        if (
            forest_map[i][j]
            == forest_map[i][edge_j]
            == forest_map[edge_i][j]
            == forest_map[edge_i][edge_j]
        ):
            squares += 1

        edge_i += 1
        edge_j += 1

    return squares


def main() -> None:
    forest_map = get_data("input.txt")
    print_map(forest_map)

    total_squares = 0
    for i in range(len(forest_map)):
        for j in range(len(forest_map[i])):
            obj = forest_map[i][j]
            if obj == TREE:
                total_squares += find_all_squares(i, j, forest_map)

    print(f"{total_squares=}")


if __name__ == "__main__":
    main()
