import ast
import random
from copy import copy
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest

from src.datastructures import NoCollisionSimpleHashTable, SimpleHashTable
from src.datastructures.binary_tree import create_tree_from_seq
from src.entities import BinaryTreeNode, Person
from src.problems import ListNode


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


def generate_data_for_subarray():
    yield TestCase(
        input_data=[13, -3, -25, 20, -3, -16, -23, 18, 20, -7, 12, -5, -22, 15, -4, 7],
        expected=sum([18, 20, -7, 12]),
    )
    with open(Path("tests/data/testcase_subarray.txt").absolute()) as f:
        yield TestCase(input_data=ast.literal_eval(f.readline()), expected=9096)
    yield TestCase(input_data=[], expected=0)


rpn_tokens = [
    TestCase(
        input_data=["2", "1", "+", "3", "*"],
        expected=9,
    ),
    TestCase(
        input_data=["4", "13", "5", "/", "+"],
        expected=6,
    ),
    TestCase(
        input_data=[
            "10",
            "6",
            "9",
            "3",
            "+",
            "-11",
            "*",
            "/",
            "*",
            "17",
            "+",
            "5",
            "+",
        ],
        expected=22,
    ),
]
two_sums_sample = [
    TestCase(
        input_data=([2, 4, 6, 7, 11, 15, 20, 22, 25, 27], 28),
        expected=[2, 7],
    ),
    TestCase(
        input_data=([2, 4, 6, 7, 11, 15, 20, 22, 24, 27], 9),
        expected=[0, 3],
    ),
    TestCase(
        input_data=([2, 7, 11, 15], 9),
        expected=[0, 1],
    ),
    TestCase(
        input_data=([3, 2, 4], 6),
        expected=[1, 2],
    ),
    TestCase(
        input_data=([3, 3], 6),
        expected=[0, 1],
    ),
]

reverse_int_sample = [
    TestCase(
        input_data=123,
        expected=321,
    ),
    TestCase(
        input_data=-123,
        expected=-321,
    ),
    TestCase(
        input_data=120,
        expected=21,
    ),
    TestCase(
        input_data=1534236469,
        expected=0,
    ),
    TestCase(
        input_data=1563847412,
        expected=0,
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
def unsorted_mass(sorted_mass):
    unsorted = copy(sorted_mass)
    random.shuffle(unsorted)
    return unsorted


@pytest.fixture
def sorted_mass():
    return list(range(random.randint(10, 20)))


@pytest.fixture
def sorted_repeated_mass():
    return [i for i in range(random.randint(3, 5)) for _ in range(random.randint(1, 5))]


@pytest.fixture
def unsorted_repeated_mass(sorted_repeated_mass):
    unsorted = copy(sorted_repeated_mass)
    random.shuffle(unsorted)
    return unsorted


@pytest.fixture
def unsorted_big_values_array():
    return [random.randint(0, 1000) for _ in range(random.randint(5, 10))]


@pytest.fixture
def sorted_big_values_array(unsorted_big_values_array):
    return sorted(unsorted_big_values_array)


@pytest.fixture
def simple_hash_table():
    return SimpleHashTable()


@pytest.fixture
def no_collision_simple_hash_table():
    return NoCollisionSimpleHashTable()


@pytest.fixture
def random_list_of_values():
    return [random.randint(0, 50) for _ in range(10)]


@pytest.fixture
def tree_node_with_min_value(random_list_of_values):
    return (create_tree_from_seq(random_list_of_values), min(random_list_of_values))


@pytest.fixture
def tree_node_with_max_value(random_list_of_values):
    return (create_tree_from_seq(random_list_of_values), max(random_list_of_values))


@pytest.fixture
def tree_node_with_sorted_list(random_list_of_values):
    return (create_tree_from_seq(random_list_of_values), sorted(random_list_of_values))


@pytest.fixture
def no_left_node_non_root():
    return create_tree_from_seq([10, 5, 7, 8, 6]).left


@pytest.fixture
def no_right_node_non_root():
    return create_tree_from_seq([10, 15, 13, 14, 12]).right


@pytest.fixture
def all_childrens_node_long_right_non_root():
    return create_tree_from_seq([10, 15, 13, 14, 12, 18, 20, 21, 19]).right


@pytest.fixture
def all_childrens_node_snake_right_non_root():
    return create_tree_from_seq([10, 15, 13, 14, 12, 20, 25, 16, 18, 19, 17]).right


@pytest.fixture
def long_children_long_min_non_root():
    return create_tree_from_seq([9, 13, 11, 10, 12, 20, 16, 25, 15, 18, 17, 19]).right


max_matrix_sum_samples = [
    TestCase(
        input_data=[[1, -1], [-1, 1]],
        expected=4,
    ),
    TestCase(input_data=[[1, 2, 3], [-1, -2, -3], [1, 2, 3]], expected=16),
]


add_two_numbers_samples = [
    TestCase(
        input_data=[[2, 4, 3], [5, 6, 4]],
        expected=[7, 0, 8],
    ),
    TestCase(input_data=[[0], [0]], expected=[0]),
    TestCase(input_data=[[9, 9, 9, 9], [9, 9]], expected=[8, 9, 0, 0, 1]),
    TestCase(
        input_data=[[9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]],
        expected=[8, 9, 9, 9, 0, 0, 0, 1],
    ),
]


def get_special_array_data():
    with open(Path("tests/data/special_array.txt").absolute()) as f:
        raw_nums, raw_queries = f.read().split()
        nums = eval(raw_nums)
        queries = eval(raw_queries)
        must_be_true = [9599, 30250, 33444]
        return TestCase(
            input_data=(nums, queries),
            expected=[i in must_be_true for i in range(len(queries))],
        )
