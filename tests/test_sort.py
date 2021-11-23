import pytest
from faker import Faker

from tasks.src.insert_sort import insert_sort
from tasks.src.select_sort import select_sort
from tasks.src.less_memory_merge_sort import merge_sort as lm_merge_sort
from tasks.src import heap_sort


f = Faker()

UNSORTED = [7, 2, 9, 8, 5, 3, 6, 10, 1, 4]
SORTED = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


@pytest.fixture
def unsorted_mass():
    return UNSORTED[:]


@pytest.fixture
def sorted_mass():
    return SORTED


@pytest.mark.parametrize("algo", (insert_sort, select_sort, lm_merge_sort, heap_sort))
def test_sort(algo, sorted_mass, unsorted_mass):
    result = algo(unsorted_mass)
    if result is None:
        assert unsorted_mass == sorted_mass
    else:
        assert result == sorted_mass
