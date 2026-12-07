from dataclasses import dataclass


@dataclass
class CommandChain:
    commands: list[str]
    overflowed: bool = False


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


def process_command(state: int, raw: str) -> int:
    if is_num(raw):
        base = str(state)
        if state == 0:
            base = ""
        state = int(base + raw)
        return state

    multiplier = "*"
    if multiplier in raw:
        multiply_by = raw.split(multiplier)[1]
        state = state * int(multiply_by)
        return state

    divider = "/"
    if divider in raw:
        divide_by = raw.split(divider)[1]
        state = state // int(divide_by)
        return state

    replacer = "->"
    if replacer in raw:
        from_n, to_n = raw.split(replacer)
        state = int(str(state).replace(from_n, to_n))
        return state

    if "oct" in raw:
        state = int(f"{state:o}")
        return state

    if "bksp" in raw:
        str_state = str(state)
        if len(str_state) == 1:
            state = 0
        else:
            state = int(str_state[:-1])
        return state

    raise ValueError(f"No idea how to process {raw}")


def find_number_from_commands(commands: list(str)) -> tuple(int, bool):
    print(f"> {commands=}")
    state = 0

    for command in commands:
        raw = command.replace("[", "").replace("]", "")

        new_state = process_command(state, raw)
        if len(str(new_state)) >= 5:
            print(f">> {state} True")
            return state, True
        state = new_state

    print(f"> {state}")
    return state, False


def can_generate_new_commands(overflowed: bool, state: int, chain_len: int) -> bool:
    if overflowed:
        return False

    if chain_len < 3:
        return True

    return state != 0


def main():
    buttons = get_data("example1.txt")
    print(buttons)

    num_map = {}

    command_chains = [CommandChain(commands=[button]) for button in buttons]

    while command_chains:
        new_chain = []
        for chain in command_chains:
            if chain.overflowed:
                continue

            num, overflowed = find_number_from_commands(chain.commands)
            if num not in num_map and not overflowed:
                num_map[num] = chain.commands

            if can_generate_new_commands(overflowed, num, len(chain.commands)):
                for button in buttons:
                    new_chain.append(CommandChain(commands=chain.commands + [button]))
        command_chains = new_chain

    total = sum(num_map)
    print(f"{total=}")


if __name__ == "__main__":
    main()
