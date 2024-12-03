"""
2109. Adding Spaces to a String
https://leetcode.com/problems/adding-spaces-to-a-string/description
"""


def add_spaces_to_string(s: str, spaces: list[int]) -> str:
    spaces = set(spaces)
    letters = []
    for i, letter in enumerate(s):
        if i in spaces:
            letters.append(" ")
        letters.append(letter)
    return "".join(letters)
