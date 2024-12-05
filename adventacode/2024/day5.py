"""
--- Day 5: Print Queue ---
278 - too low
"""

from collections import defaultdict


def example_input():
    return """
47|53
97|13
97|61
97|47
75|29
61|13
75|53
29|13
97|29
53|29
61|53
97|53
61|29
47|13
75|47
97|75
47|61
75|61
47|29
75|13
53|13

75,47,61,53,29
97,61,53,29,13
75,29,13
75,97,47,61,53
61,13,29
97,13,75,29,47
    """


def puzzle_input():
    with open("day5.txt") as f:
        return f.read()


def get_input(raw):
    raw_rules, raw_update = raw.split("\n\n")
    rules = []
    for rule in raw_rules.split():
        before, after = rule.split("|")
        rules.append((int(before), int(after)))

    updates = [[int(i) for i in row.split(",")] for row in raw_update.split()]
    return rules, updates


def part1():
    rules, updates = get_input(puzzle_input())
    # rules, updates = get_input(example_input())

    rule_map = defaultdict(list)
    for before, after in rules:
        rule_map[before].append(after)

    good = []
    result = 0
    for update in updates:
        seen = set()
        valid = True
        for num in update:
            for before in rule_map[num]:
                if before in seen:
                    valid = False
                    break
            seen.add(num)
        if valid:
            good.append(update)
            result += update[len(update) // 2]

    print(f"Part 1 Answer: {result}")


def get_invalid_index(update, rule_map) -> None | int:
    seen = set()
    for i, num in enumerate(update):
        for before in rule_map[num]:
            if before in seen:
                return i
        seen.add(num)
    return None


def part2():
    rules, updates = get_input(puzzle_input())

    rule_map = defaultdict(list)
    for before, after in rules:
        rule_map[before].append(after)

    invalid = []
    for update in updates:
        if get_invalid_index(update, rule_map) is not None:
            invalid.append(update)

    result = 0
    for update in invalid:
        while (i := get_invalid_index(update, rule_map)) is not None:
            update[i] ,update[i - 1] = update[i - 1], update[i]
        result += update[len(update) // 2]

    print(f"Part 2 Answer: {result}")


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
