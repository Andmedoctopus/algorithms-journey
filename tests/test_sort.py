import pytest

from tasks.src.sorts import (
    insert_sort,
    select_sort,
    lm_merge_sort,
    heap_sort,
    quick_sort,
    count_sort,
    radix_sort,
    bucket_sort,
)


def check_result_of_algorithm(algo, unsorted_array, sorted_array):
    result = algo(unsorted_array)
    if result is None:
        assert unsorted_array == sorted_array
    else:
        assert result == sorted_array


@pytest.mark.parametrize(
    "algo",
    (
        insert_sort,
        select_sort,
        lm_merge_sort,
        heap_sort,
        quick_sort,
        count_sort,
        bucket_sort,
    ),
)
def test_sort(algo, sorted_mass, unsorted_mass):
    check_result_of_algorithm(
        algo, unsorted_array=unsorted_mass, sorted_array=sorted_mass
    )


@pytest.mark.parametrize("algo", (count_sort,))
def test_sort__with_repated_values_in_array(
    algo, sorted_repeated_mass, unsorted_repeated_mass
):
    check_result_of_algorithm(
        algo, unsorted_array=unsorted_repeated_mass, sorted_array=sorted_repeated_mass
    )


def test_radix_sort__with_big_values_in_array(
    sorted_big_values_array, unsorted_big_values_array
):
    check_result_of_algorithm(
        radix_sort,
        unsorted_array=unsorted_big_values_array,
        sorted_array=sorted_big_values_array,
    )
