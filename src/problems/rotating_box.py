# 1861. Rotating the Box
# https://leetcode.com/problems/rotating-the-box/description/

from dataclasses import dataclass


STONE = "#"
EMPTY = "."
OBSTACLE = "*"


@dataclass
class Box:
    box: list[list[str]]

    def display_top(self):
        print("=" * (len(self.box[0]) * 2 + 1))

    def display(self):
        self.display_top()
        for row in self.box:
            print("|", end="")
            print(" ".join(row), end="")
            print("|")
        self.display_top()


def rotate_matrix_to_right(matrix: list[list]) -> list[list]:
    rotated = []
    for j in range(len(matrix[0])):
        row = []
        for i in range(len(matrix)):
            row.append(matrix[i][j])
        rotated.append(list(reversed(row)))
    return rotated


def apply_right_side_gravity(box: list[list[str]]) -> list[list[str]]:
    for row in box:
        drop_index = len(row) - 1
        for i in range(len(row) - 1, -1, -1):
            if row[i] == OBSTACLE:
                drop_index = i - 1
            elif row[i] == STONE:
                row[i], row[drop_index] = row[drop_index], row[i]
                drop_index -= 1
    return box


def rotate_box(box: list[list[str]]) -> list[list[str]]:
    Box(box).display()
    box_with_gravity = apply_right_side_gravity(box)
    Box(box_with_gravity).display()
    rotated_box = rotate_matrix_to_right(box_with_gravity)
    Box(rotated_box).display()
    return rotated_box
