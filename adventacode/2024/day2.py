"""
--- Day 2: Red-Nosed Reports ---
wrong:
637 - too high
601 - too low
589 - too low
"""


def get_reports():
    with open("day2.txt") as f:
        return [[int(j) for j in i.split()] for i in f.readlines()]


def example_data():
    example = """
    7 6 4 2 1
    1 2 7 8 9
    9 7 6 2 1
    1 3 2 4 5
    8 6 4 4 1
    1 3 6 7 9
    """
    return [[int(j) for j in i.split()] for i in example.strip().split("\n")]


def is_report_safe(report, dampenered=False) -> bool:
    prev_sign = None
    for i in range(len(report) - 1):
        diff = report[i] - report[i + 1]
        current_sign = 1 if diff > 0 else -1
        if prev_sign is None:
            prev_sign = current_sign

        if not (1 <= abs(diff) <= 3) or current_sign != prev_sign:
            if dampenered:
                return False
            for i in range(len(report)):
                fixed_report = [value for j, value in enumerate(report) if i != j]
                if is_report_safe(fixed_report, True):
                    return True
            return False
    return True


def main():
    reports = get_reports()
    safe_repots = sum(is_report_safe(report) for report in reports)

    print(f"Answer: {safe_repots}")


if __name__ == "__main__":
    main()
