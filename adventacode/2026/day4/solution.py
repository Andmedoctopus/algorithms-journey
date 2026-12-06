UNKNOWN = "?"
ANY_CODE = "_"


def get_data(filename) -> list[str]:
    with open(filename) as f:
        result = [line.strip() for line in f]
    return result


def check_if_code_is_repeatable(barcode: str, repeatable_code: list[str]) -> bool:
    for i in range(len(barcode)):
        rep_i = i % len(repeatable_code)
        barcode_color = barcode[i]
        if repeatable_code[rep_i] == ANY_CODE and barcode_color != UNKNOWN:
            print(f"setting any code to for {rep_i} to {barcode_color}")
            repeatable_code[rep_i] = barcode_color
        code_color = repeatable_code[rep_i]
        print(f"> checking {i} {code_color} {barcode_color}")

        if (
            code_color != ANY_CODE
            and barcode_color != UNKNOWN
            and barcode_color != code_color
        ):
            print(f"failed on {i=} {barcode_color}")
            return False

    return True


def find_shortest_code(barcode: str):
    is_repeatable = False
    code_length = 1
    repeatable_code = []

    print(f"{barcode=}")

    while not is_repeatable:
        for code in barcode[:code_length]:
            color = ANY_CODE
            if code != UNKNOWN:
                color = code
            repeatable_code.append(color)

        print(f"{repeatable_code=}")

        is_repeatable = check_if_code_is_repeatable(barcode, repeatable_code)

        if not is_repeatable:
            repeatable_code = []
            code_length += 1

    print(f"{repeatable_code=} {code_length=}")
    return code_length


def main():
    barcodes = get_data("input.txt")
    print(barcodes)

    barcode = "".join(i.strip() for i in barcodes)
    print(f">>>> {barcode}")
    total = find_shortest_code(barcode)

    print(f"{total=}")


if __name__ == "__main__":
    main()
