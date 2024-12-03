"""
--- Day 2: Red-Nosed Reports ---
"""

def get_reports():
    with open('day2.txt') as f:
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
    return [[int(j) for j in i.split()] for i in example.strip().split('\n')]

def is_report_safe(report, dampenered=False) -> bool:
    prev_sign = None
    for i in range(len(report) - 1):
        diff = report[i] - report[i+1]
        current_sign = 1 if diff > 0 else -1
        if prev_sign is None:
            prev_sign = current_sign

        if not(1 <= abs(diff) <= 3) or current_sign != prev_sign:
            fixed_report1 = report[:]
            del fixed_report1[i]
            fixed_report2 = report[:]
            del fixed_report2[i + 1]
            if dampenered:
                return False
            return is_report_safe(fixed_report1, True) or is_report_safe(fixed_report2, True)
    return True

def main():
    reports = get_reports()
    safe_repots = sum(is_report_safe(report) for report in reports)
    print(safe_repots)


if __name__ == '__main__':
    main()
