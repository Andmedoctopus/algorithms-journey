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
        print()
    print(">>>>")


def are_all_vertices_tree(from_point, to_point, forest_map) -> list[tuple]:
    previous_point = from_point
    next_point = to_point
    i_border = len(forest_map)
    j_border = len(forest_map[from_point[0]])

    coordinates = []
    for _ in range(4):
        vector = (next_point[0] - previous_point[0], next_point[1] - previous_point[1])

        spined_vector = (vector[1], -vector[0])
        previous_point = next_point
        next_point = (
            next_point[0] + spined_vector[0],
            next_point[1] + spined_vector[1],
        )

        print(f"{previous_point=} {next_point=}")
        if (
            next_point[0] < 0
            or next_point[0] < 0
            or next_point[0] >= i_border
            or next_point[1] >= j_border
        ):
            return []

        if forest_map[next_point[0]][next_point[1]] != TREE:
            return []
        coordinates.append(previous_point)

    return coordinates


def saw_this_square(square, counted) -> bool:
    for coordinates in counted:
        for shift in range(len(square)):
            shifted_square = square[shift : len(square)] + square[0:shift]
            if shifted_square == coordinates:
                return True
    return False


def find_all_squares(init_i, init_j, forest_map) -> int:
    squares = 0
    counted = []
    for i in range(init_i, len(forest_map)):
        for j in range(init_j, len(forest_map[i])):
            if (i, j) == (init_i, init_j):
                continue
            if forest_map[i][j] == TREE:
                print(f"> going to check {(init_i, init_j)=} {(i, j)=}")
                square_coordinates = are_all_vertices_tree(
                    (init_i, init_j), (i, j), forest_map
                )
                if square_coordinates and not saw_this_square(
                    square_coordinates, counted
                ):
                    print("is a square")
                    counted.append(square_coordinates)
                    squares += 1

    return squares


def main() -> None:
    forest_map = get_data("example4.txt")
    print_map(forest_map)

    total_squares = 0
    for i in range(len(forest_map)):
        for j in range(len(forest_map[i])):
            if forest_map[i][j] == TREE:
                total_squares += find_all_squares(i, j, forest_map)

    print(f"{total_squares=}")


if __name__ == "__main__":
    main()
