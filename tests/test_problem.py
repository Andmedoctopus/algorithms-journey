import pytest

from src.problems import (
    CodewarUser,
    ListNode,
    add_spaces_to_string,
    add_two_numbers,
    can_make_subsequence,
    check_if_n_and_its_double_exists,
    eval_rpn,
    find_celebrity,
    find_champion_ii,
    find_max_sub_array_less_mem,
    find_max_subarray,
    is_array_special,
    max_ints_from_range,
    max_matrix_sum,
    paths,
    phone_letter_combination,
    reverse_int_with_math,
    reverse_int_with_str,
    rotate_box,
    shortest_distance_after_queries,
    temperature,
    two_sum,
)

from .conftest import (
    TestCase,
    add_two_numbers_samples,
    generate_data_for_subarray,
    get_special_array_data,
    max_matrix_sum_samples,
    reverse_int_sample,
    rpn_tokens,
    temperature_samples,
    two_sums_sample,
)
from .data.max_int_from_range import array as max_int_array
from .data.shortest_distance_after_queriest_data import big_queries, big_query_expected
from .five_digits_words import five_digits_words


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
    "input_data, expected", ((i.input_data, i.expected) for i in two_sums_sample)
)
def test_two_sums(input_data, expected):
    assert two_sum(*input_data) == expected


@pytest.mark.parametrize(
    "input_data, expected", ((i.input_data, i.expected) for i in reverse_int_sample)
)
def test_reverse_int_with_str(input_data, expected):
    assert reverse_int_with_str(input_data) == expected


@pytest.mark.parametrize(
    "input_data, expected", ((i.input_data, i.expected) for i in reverse_int_sample)
)
def test_reverse_int_with_math(input_data, expected):
    assert reverse_int_with_math(input_data) == expected


def test_rotate_box__one_row():
    box = [["#", ".", "#"]]
    assert rotate_box(box) == [["."], ["#"], ["#"]]


def test_rotate_box__matrix_parallel_obsacle():
    box = [["#", ".", "*", "."], ["#", "#", "*", "."]]
    assert rotate_box(box) == [["#", "."], ["#", "#"], ["*", "*"], [".", "."]]


def test_rotate_box__complex():
    box = [
        ["#", "#", "*", ".", "*", "."],
        ["#", "#", "#", "*", ".", "."],
        ["#", "#", "#", ".", "#", "."],
    ]
    assert rotate_box(box) == [
        [".", "#", "#"],
        [".", "#", "#"],
        ["#", "#", "*"],
        ["#", "*", "."],
        ["#", ".", "*"],
        ["#", ".", "."],
    ]


def test_rotate_rotation():
    box = [
        ["1", "2", "3"],
        ["4", "5", "6"],
    ]
    assert rotate_box(box) == [
        ["4", "1"],
        ["5", "2"],
        ["6", "3"],
    ]


@pytest.mark.parametrize(
    "matrix, expected",
    ((i.input_data, i.expected) for i in max_matrix_sum_samples),
)
def test_max_matrix_sum(matrix, expected):
    assert max_matrix_sum(matrix) == expected


def convert_number_to_linked_list(number):
    root = prev = ListNode(number[0])
    for val in number[1:]:
        digit = ListNode(val)
        prev.next = digit
        prev = digit
    return root


def convert_linked_list_to_number(ll: ListNode):
    result = []
    while True:
        result.append(ll.val)
        if ll.next is None:
            break
        ll = ll.next

    return result


@pytest.mark.parametrize(
    "numbers, expected",
    ((i.input_data, i.expected) for i in add_two_numbers_samples),
)
def test_add_two_numbers(numbers, expected):
    number1, number2 = numbers
    result = add_two_numbers(
        convert_number_to_linked_list(number1), convert_number_to_linked_list(number2)
    )
    assert convert_linked_list_to_number(result) == expected


@pytest.mark.parametrize(
    "digits, expected",
    (
        (i.input_data, i.expected)
        for i in [
            TestCase(
                input_data="23",
                expected=["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"],
            ),
            TestCase(input_data="", expected=[]),
            TestCase(input_data="2", expected=["a", "b", "c"]),
            TestCase(
                input_data="263734",
                expected=five_digits_words,
            ),
        ]
    ),
)
def test_phone_letter_combination(digits, expected):
    assert set(phone_letter_combination(digits)) == set(expected)


@pytest.mark.parametrize(
    "input_data, expected",
    (
        (i.input_data, i.expected)
        for i in [
            TestCase(
                input_data=(3, [[0, 1], [1, 2]]),
                expected=0,
            ),
            TestCase(input_data=(4, [[0, 2], [1, 3], [1, 2]]), expected=-1),
            TestCase(input_data=(1, []), expected=0),
            TestCase(input_data=(2, []), expected=-1),
            TestCase(input_data=(3, [[0, 1]]), expected=-1),
            TestCase(input_data=(3, [[0, 2], [1, 0]]), expected=1),
        ]
    ),
)
def test_find_champoin_ii(input_data, expected):
    assert find_champion_ii(*input_data) == expected


@pytest.mark.parametrize(
    "input_data, expected",
    (
        (i.input_data, i.expected)
        for i in [
            TestCase(
                input_data=(5, [[2, 4], [0, 2], [0, 4]]),
                expected=[3, 2, 1],
            ),
            TestCase(input_data=(4, [[0, 3], [0, 2]]), expected=[1, 1]),
            TestCase(input_data=(6, [[1, 4], [0, 2]]), expected=[3, 3]),
            TestCase(
                input_data=(
                    500,
                    big_queries,
                ),
                expected=big_query_expected,
            ),
        ]
    ),
)
def test_shortest_distance_after_queries(input_data, expected):
    assert shortest_distance_after_queries(*input_data) == expected


@pytest.mark.parametrize(
    "array, expected",
    (
        (i.input_data, i.expected)
        for i in [
            TestCase(
                input_data=[10, 2, 5, 3],
                expected=True,
            ),
            TestCase(input_data=[3, 1, 7, 11], expected=False),
            TestCase(input_data=[7, 1, 14, 11], expected=True),
            TestCase(input_data=[4, -7, 11, 4, 18], expected=False),
            TestCase(input_data=[0, 0], expected=True),
        ]
    ),
)
def test_check_if_n_and_its_double_exists(array, expected):
    assert check_if_n_and_its_double_exists(array) == expected


@pytest.mark.parametrize(
    "input_data, expected",
    (
        (i.input_data, i.expected)
        for i in [
            TestCase(
                input_data=("EnjoyYourCoffee", [5, 9]), expected="Enjoy Your Coffee"
            ),
            TestCase(
                input_data=("LeetcodeHelpsMeLearn", [8, 13, 15]),
                expected="Leetcode Helps Me Learn",
            ),
            TestCase(
                input_data=("icodeinpython", [1, 5, 7, 9]), expected="i code in py thon"
            ),
            TestCase(input_data=("spacing", list(range(7))), expected=" s p a c i n g"),
        ]
    ),
)
def test_add_spaces_to_string(input_data, expected):
    assert add_spaces_to_string(*input_data) == expected


@pytest.mark.parametrize(
    "input_data, expected",
    (
        (i.input_data, i.expected)
        for i in [
            TestCase(input_data=("abc", "ad"), expected=True),
            TestCase(input_data=("zc", "ad"), expected=True),
            TestCase(input_data=("ab", "d"), expected=False),
        ]
    ),
)
def test_can_make_subsequence(input_data, expected):
    assert can_make_subsequence(*input_data) == expected


@pytest.mark.parametrize(
    "input_data, expected",
    (
        (i.input_data, i.expected)
        for i in [
            TestCase(input_data=([1, 6, 5], 5, 6), expected=2),
            TestCase(input_data=([1, 2, 3, 4, 5, 6, 7], 8, 1), expected=0),
            TestCase(input_data=([11], 7, 50), expected=7),
            TestCase(input_data=(max_int_array, 5080, 14), expected=4),
        ]
    ),
)
def test_max_ints_from_range(input_data, expected):
    assert max_ints_from_range(*input_data) == expected


@pytest.mark.parametrize(
    "input_data, expected",
    (
        (i.input_data, i.expected)
        for i in [
            TestCase(input_data=([3, 4, 1, 2, 6], [[0, 4]]), expected=[False]),
            TestCase(
                input_data=([4, 3, 1, 6], [[0, 2], [2, 3]]), expected=[False, True]
            ),
            get_special_array_data(),
        ]
    ),
)
def test_special_array_ii(input_data, expected):
    assert is_array_special(*input_data) == expected


@pytest.mark.parametrize(
    "task_rank, rank, progress",
    (
        (-8, -8, 3),
        (-7, -8, 10),
        (-6, -8, 40),
        (-5, -8, 90),
        (-4, -7, 60),
    ),
)
def test_codewars_ranking(task_rank, rank, progress):
    user = CodewarUser()
    user.inc_progress(task_rank)
    assert user.rank == rank
    assert user.progress == progress


def test_codewars_ranking_diff():
    user = CodewarUser(-1)
    user.inc_progress(1)
    assert user.rank == -1
    assert user.progress == 10


def test_codewars_ranking_2():
    user = CodewarUser()
    user.inc_progress(1)
    assert user.rank == -2
    assert user.progress == 40
    user.inc_progress(1)
    assert user.rank == -2
    assert user.progress == 80
