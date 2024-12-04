"""
https://leetcode.com/problems/make-string-a-subsequence-using-cyclic-increments/description
2825. Make String a Subsequence Using Cyclic Increments
"""


def can_make_subsequence(str1: str, str2: str) -> bool:
    i = 0
    j = 0
    at_least_one_match = False
    while i < len(str1) and j < len(str2):
        string_letter = str1[i]
        sub_string_letter = str2[j]

        if string_letter == "z":
            incremented = "a"
        else:
            incremented = chr(ord(string_letter) + 1)

        i += 1
        if sub_string_letter == string_letter or sub_string_letter == incremented:
            j += 1
            at_least_one_match = True
    return at_least_one_match and j == len(str2)

    for i in range(len(str2)):
        matched = False
        for l in str1:
            letter = str2[i]
            if l == "z":
                incremented = "a"
            else:
                incremented = chr(ord(l) + 1)
            if letter == l or letter == incremented:
                matched = True
                break
        if not matched:
            return False
    return True
