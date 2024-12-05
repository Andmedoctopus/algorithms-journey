"""
--- Day 5: Print Queue ---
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
            result += update[len(update) // 2]

    print(f"Part 1 Answer: {result}")


def main():
    part1()


if __name__ == "__main__":
    main()
