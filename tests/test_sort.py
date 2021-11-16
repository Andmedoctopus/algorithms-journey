import pytest
from faker import Faker
from .insert_sort import insert_sort
from .merge_sort import merge_sort
from .select_sort import select_sort
from .less_memory_merge_sort import merge_sort as lm_merge_sort



f = Faker()

UNSORTED = [7, 2, 9, 8, 5, 3, 6, 10, 1, 4]
SORTED = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

@pytest.fixture
def unsorted_mass():
    return UNSORTED

@pytest.fixture
def sorted_mass():
    return SORTED


@pytest.mark.parametrize('alog', (merge_sort, insert_sort,  select_sort, lm_merge_sort))
def test_sort(alog, sorted_mass, unsorted_mass):
    result = alog(unsorted_mass)
    if result is None:
        assert unsorted_mass == sorted_mass
    else:
        assert alog(unsorted_mass) == sorted_mass
