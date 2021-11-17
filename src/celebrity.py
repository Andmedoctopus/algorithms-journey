from typing import List


class Person:
    def __init__(self, name, know_person_seq=None):
        self.name = name
        self.know_person_seq = know_person_seq or {}

    def knows(self, person):
        return person.name in self.know_person_seq

    def __repr__(self):
        return f"Person({self.name})"


def find_celebrity(persons: List[Person]):
    l_index = 0
    r_index = len(persons) - 1

    while l_index != r_index:
        if persons[l_index].knows(persons[r_index]):
            l_index += 1
        else:
            r_index -= 1

    celebrity = persons[l_index]

    for i in range(len(persons)):
        other_person = persons[i]
        if (
            i != l_index
            and not other_person.knows(celebrity)
            or celebrity.knows(other_person)
        ):
            return None

    return celebrity
