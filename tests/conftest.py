from typing import Any
from dataclasses import dataclass
import pytest
from tasks.src.celebrity import Person


@dataclass
class TestCase:
    input_data: Any
    expected: Any


temperature_samples = [
    TestCase(
        input_data=[13, 12, 15, 11, 9, 12, 16],
        expected=[2, 1, 4, 2, 1, 1, 0],
    ),
    TestCase(
        input_data=[89, 62, 70, 58, 47, 47, 46, 76, 100, 70],
        expected=[8, 1, 5, 4, 3, 2, 1, 1, 0, 0],
    ),
]


@pytest.fixture
def exit_point():
    return (4, 5)


@pytest.fixture
def expected_path_result():
    return 35


@pytest.fixture
def celebrity():
    return Person("Michle")


@pytest.fixture
def non_celebrity():
    return Person("Michle", {"Ivan"})


@pytest.fixture
def people():
    return [
        Person(
            "John",
            {
                "Michle",
                "Ivan",
            },
        ),
        Person(
            "Stan",
            {
                "John",
                "Michle",
                "Ivan",
            },
        ),
        Person(
            "Ivan",
            {
                "John",
                "Michle",
            },
        ),
    ]


@pytest.fixture
def people_with_celebrity(people, celebrity):
    people.append(celebrity)
    return people


@pytest.fixture
def people_without_celebrity(people, non_celebrity):
    people.append(non_celebrity)
    return people


@pytest.fixture
def max_subarray_array():
    return [13, -3, -25, 20, -3, -16, -23, 18, 20, -7, 12, -5, -22, 15, -4, 7]


@pytest.fixture
def max_subarray_expected():
    return [18, 20, -7, 12]
