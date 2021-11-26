from typing import Any, Optional
from dataclasses import dataclass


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

    def is_root(self):
        return self.parent is None

    def get_root(self) -> "BinaryTreeNode":
        node = self
        while node.parent is not None:
            node = node.parent
        return node

    def set_root(self, node):
        root = self.get_root()
        root.left.parent = root.right.parent = node

    def as_dict(self):
        result = {"value": self.value}
        if self.left is not None:
            result["left"] = self.left.as_dict()

        if self.right is not None:
            result["right"] = self.right.as_dict()

        return result
