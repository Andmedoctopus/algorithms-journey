def get_data(filename) -> str:
    with open(filename) as f:
        result = f.readline().strip()
    return result


def main():
    program = get_data("input.txt")

    diffs = []
    i = last_position = 0
    i = 0

    color_map = "roygbv"

    for color in program:
        print(f"{color=}")
        print(f"> {i=} {last_position=}")
        if last_position == i:
            i += 1
        while color_map[i % len(color_map)] != color:
            print(f"{color_map[i % len(color_map)]=} {i=}")
            i += 1
        print(f"after a while {color_map[i % len(color_map)]=} {i=}")
        diffs.append(i - last_position)
        last_position = i

    print(diffs)
    diff_sum = sum(diffs)
    print(diff_sum)


if __name__ == "__main__":
    main()
