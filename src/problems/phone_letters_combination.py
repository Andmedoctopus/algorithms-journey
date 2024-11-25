# https://leetcode.com/problems/letter-combinations-of-a-phone-number/description/
buttons = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz",
}


def accumulate(letters, combinations):
    result = []
    for combination_word in combinations:
        for letter in letters:
            result.append(combination_word + letter)
    return result


def phone_letter_combination(digits: str) -> list[str]:
    to_mul = [buttons[digit] for digit in digits]
    if not to_mul:
        return []
    accumulator = list(to_mul[0])
    for letters in to_mul[1:]:
        accumulator = accumulate(letters, accumulator)
    return accumulator
