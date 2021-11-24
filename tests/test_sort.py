import pytest
from faker import Faker

from tasks.src.sorts import (
    insert_sort,
    select_sort,
    lm_merge_sort,
    heap_sort,
    quick_sort,
)


f = Faker()

UNSORTED = [7, 2, 9, 8, 5, 3, 6, 10, 1, 4]
SORTED = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


@pytest.fixture
def unsorted_mass():
    return UNSORTED[:]


@pytest.fixture
def sorted_mass():
    return SORTED


@pytest.mark.parametrize(
    "algo", (insert_sort, select_sort, lm_merge_sort, heap_sort, quick_sort)
)
def test_sort(algo, sorted_mass, unsorted_mass):
    result = algo(unsorted_mass)
    if result is None:
        assert unsorted_mass == sorted_mass
    else:
        assert result == sorted_mass
