import pytest

from src.problems import (
    temperature,
    paths,
    find_celebrity,
    find_max_sub_array_less_mem,
    find_max_subarray,
    eval_rpn,
    two_sum
)


from .conftest import temperature_samples, generate_data_for_subarray, rpn_tokens


@pytest.mark.parametrize(
    "temperature_days, expected_temperature_days",
    ((i.input_data, i.expected) for i in temperature_samples),
)
def test__temperature_search__pass(temperature_days, expected_temperature_days):
    assert temperature(temperature_days) == expected_temperature_days


def test__find_count_of_paths_in_square__pass(exit_point, expected_path_result):
    assert paths(*exit_point) == expected_path_result


def test_find_celebrity__with_celebrity__return_celebrity(
    people_with_celebrity, celebrity
):
    assert find_celebrity(people_with_celebrity) == celebrity


def test_find_celebrity__with_celebrity__return_nothing(people_without_celebrity):
    assert find_celebrity(people_without_celebrity) is None


@pytest.mark.parametrize(
    "max_subarray_array, max_subarray_expected",
    ((i.input_data, i.expected) for i in generate_data_for_subarray()),
)
def test_find_max_subarray_index_version(max_subarray_array, max_subarray_expected):
    result = find_max_sub_array_less_mem(max_subarray_array)
    assert (
        sum(max_subarray_array[result.left_index : result.right_index + 1])
        == max_subarray_expected
    )


@pytest.mark.parametrize(
    "max_subarray_array, max_subarray_expected",
    ((i.input_data, i.expected) for i in generate_data_for_subarray()),
)
def test_find_max_subarray(max_subarray_array, max_subarray_expected):
    result = find_max_subarray(max_subarray_array)
    assert result.max_sum == max_subarray_expected


@pytest.mark.parametrize(
    "input_data, expected", ((i.input_data, i.expected) for i in rpn_tokens)
)
def test_eval_rpn(input_data, expected):
    assert eval_rpn(input_data) == expected


@pytest.mark.parametrize(
    "input_data, expected",
    [
        (list(range(1, 3)), 1.5),
        (list(range(1, 4)), 2),
        (list(range(1, 5)), 2.5),
        (list(range(1, 6)), 3),
        (list(range(1, 7)), 3.5),
        (list(range(1, 8)), 4),
        (list(range(1, 9)), 4.5),
        (list(range(1, 10)), 5),
        (list(range(1, 11)), 5.5),
        ([-1, -2], -1.5),
        ([-1, -2, -3], -2),
        ([-1, -2, -3, -4], -2.5),
    ],
)
def test_find_median(find_median_service, input_data, expected):
    for value in input_data:
        find_median_service.add_value(value)

    assert find_median_service.find_median() == expected


def test_lru_cache(lru_cache_class):
    cache = lru_cache_class(2)
    cache.put(1,1)
    cache.put(2,2)
    assert cache.get(1) == 1

    cache.put(3,3)
    assert cache.get(2) == -1

    cache.put(4,4)
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4

def test_lru_cache__rewrite_keys(lru_cache_class):
    cache = lru_cache_class(2)
    cache.put(2,1)
    cache.put(2,2)
    assert cache.get(2) == 2

    cache.put(1,1)
    cache.put(4,1)
    assert cache.get(2) == -1


def test_two_sum(two_sum_testcase):
    two
