import pytest

from tasks.src.temperature import temperature
from tasks.src.best_path import paths
from tasks.src.celebrity import find_celebrity
from tasks.src.find_max_subarray_index_version import (
    find_max_subarray as find_max_sub_array_less_mem,
)
from tasks.src.find_max_subarray import find_max_subarray
from tasks.src.reverse_polish_notation_evaluate import eval_rpn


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
    "input_data, expected",
    ((i.input_data, i.expected) for i in rpn_tokens)
)
def test_eval_rpn(input_data, expected):
    assert eval_rpn(input_data) == expected
