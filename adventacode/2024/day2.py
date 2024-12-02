"""
--- Day 2: Red-Nosed Reports ---
"""

def get_reports():
    with open('day2.txt') as f:
        return [[int(j) for j in i.split()] for i in f.readlines()]

def main():
    reports = get_reports()
    safe_repots = 0
    for report in reports:
        prev_sign = None
        safe = True
        for i in range(len(report) - 1):
            diff = report[i] - report[i+1]
            current_sign = 1 if diff > 0 else -1
            if prev_sign is None:
                prev_sign = current_sign

            if not(1 <= abs(diff) <= 3) or current_sign != prev_sign:
                safe = False
                break
        if safe:
            safe_repots += 1
    print(safe_repots)


if __name__ == '__main__':
    main()
