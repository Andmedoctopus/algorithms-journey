from dataclasses import dataclass
from typing import Any, Optional

from src.constants import NodeColor


class Person:
    def __init__(self, name, know_person_seq=None):
        self.name = name
        self.know_person_seq = know_person_seq or {}

    def knows(self, person):
        return person.name in self.know_person_seq

    def __repr__(self):
        return f"Person({self.name})"


@dataclass
class HashTableNode:
    key: Any
    value: Any


@dataclass
class BinaryTreeNode:
    value: Any
    left: Optional["BinaryTreeNode"] = None
    right: Optional["BinaryTreeNode"] = None
    parent: Optional["BinaryTreeNode"] = None

    @property
    def is_root(self):
        return self.parent is None

    @property
    def is_parents_left(self):
        return self.parent.left is self

    @property
    def is_parents_right(self):
        return not self.is_parents_left

    def get_root(self) -> "BinaryTreeNode":
        node = self
        while node.parent is not None:
            node = node.parent
        return node

    def set_root(self, node):
        root = self.get_root()
        root.left.parent = root.right.parent = node

    def get_descendant(self):
        return self.parent.parent

    def get_left_uncle(self):
        return self.get_descendant().left

    def get_right_uncle(self):
        return self.get_descendant().right

    def as_dict(self):
        result = {"value": self.value}
        if self.left is not None:
            result["left"] = self.left.as_dict()

        if self.right is not None:
            result["right"] = self.right.as_dict()

        return result


@dataclass
class ColoredBinaryTreeNode:
    color: NodeColor = NodeColor.RED


empty_node = BinaryTreeNode(value=None)
