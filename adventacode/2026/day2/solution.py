from collections import Counter


def get_data(filename) -> str:
    with open(filename) as f:
        result = f.readline().strip()
    return result


def reprogram(program, color_map):
    program_counter = Counter(program)
    order = ""
    current_position = 0
    while set(order) != set(program_counter):
        distance = {}
        for color in program_counter:
            if color in order:
                continue
            print(f">> {color}")
            for i in range(current_position, len(color_map) + current_position):
                print(f"{i=}")
                if color == color_map[i % len(color_map)]:
                    diff = i - current_position
                    if diff == 0:
                        diff = len(color_map)
                    distance[color] = {"diff": diff, "position": i % len(color_map)}
                    break
        print(f"{distance=}")
        furthest = max(distance.items(), key=lambda x: x[1]["diff"])
        print(f"{furthest=}")
        furthest_color = furthest[0]
        current_position = furthest[1]["position"]

        order += furthest_color
    print(f"{order=}")

    new_program = "".join(i * program_counter[i] for i in order)
    print(f"{new_program=}")
    return new_program


def main():
    program = get_data("input.txt")

    diffs = []
    i = last_position = 0
    i = 0

    color_map = "roygbv"
    program = reprogram(program, color_map)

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
