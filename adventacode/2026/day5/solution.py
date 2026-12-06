from itertools import product


def get_data(filename) -> list[str]:
    with open(filename) as f:
        data = f.readline().split()
    return data


def is_num(val: str):
    try:
        int(val)
        return True
    except ValueError:
        return False


def find_number_from_command(commands: list(str)) -> int:
    print(f"> {commands=}")

    state = 0

    for command in commands:
        raw = command.replace("[", "").replace("]", "")

        if is_num(raw):
            base = str(state)
            if state == 0:
                base = ""
            state = int(base + raw)

        multiplier = "*"
        if multiplier in raw:
            multiply_by = raw.split(multiplier)[1]
            state = state * int(multiply_by)

        divider = "/"
        if divider in raw:
            divide_by = raw.split(divider)[1]
            state = state // int(divide_by)

        replacer = "->"
        if replacer in raw:
            from_n, to_n = raw.split(replacer)
            state = int(str(state).replace(from_n, to_n))

        if "oct" in raw:
            state = int(f"{state:o}")

        if "bksp" in raw:
            str_state = str(state)
            if len(str_state) == 1:
                state = 0
            else:
                state = int(str_state[:-1])

    print(f"> {state}")
    return state


def main():
    buttons = get_data("input.txt")
    print(buttons)

    commands = []
    for i in range(1, 4):
        commands.extend(list(product(buttons, repeat=i)))

    num_map = {}
    for command_set in commands:
        num = find_number_from_command(command_set)
        if num not in num_map:
            num_map[num] = command_set

    total = sum(num_map)
    print(f"{total=}")


if __name__ == "__main__":
    main()
