from typing import Any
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
