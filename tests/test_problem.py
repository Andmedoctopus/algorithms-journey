import pytest

from src.problems import (
    eval_rpn,
    find_celebrity,
    find_max_sub_array_less_mem,
    find_max_subarray,
    paths,
    temperature,
    two_sum,
    reverse_int_with_str,
    reverse_int_with_math,
    rotate_box,
    max_matrix_sum,
    add_two_numbers,
    ListNode,
    phone_letter_combination,
    find_champion_ii,
    shortest_distance_after_queries,
)

from .five_digits_words import five_digits_words
from .conftest import (
    TestCase,
    generate_data_for_subarray,
    rpn_tokens,
    temperature_samples,
    two_sums_sample,
    reverse_int_sample,
    max_matrix_sum_samples,
    add_two_numbers_samples,
)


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
                    [
                        [63, 266],
                        [66, 279],
                        [478, 490],
                        [280, 400],
                        [27, 82],
                        [237, 378],
                        [219, 265],
                        [110, 347],
                        [315, 494],
                        [93, 205],
                        [165, 226],
                        [362, 460],
                        [70, 101],
                        [200, 327],
                        [373, 464],
                        [37, 168],
                        [122, 417],
                        [27, 94],
                        [129, 362],
                        [189, 402],
                        [71, 355],
                        [311, 424],
                        [100, 120],
                        [28, 455],
                        [114, 498],
                        [55, 307],
                        [28, 499],
                        [20, 42],
                        [104, 472],
                        [115, 334],
                        [53, 89],
                        [191, 279],
                        [111, 475],
                        [221, 432],
                        [194, 486],
                        [73, 434],
                        [154, 348],
                        [26, 266],
                        [128, 283],
                        [80, 146],
                        [128, 425],
                        [282, 462],
                        [63, 427],
                        [38, 160],
                        [120, 331],
                        [226, 263],
                        [329, 413],
                        [76, 182],
                        [58, 67],
                        [62, 386],
                        [200, 260],
                        [368, 374],
                        [218, 227],
                        [106, 430],
                        [18, 444],
                        [65, 271],
                        [99, 201],
                        [154, 439],
                        [121, 183],
                        [169, 205],
                        [433, 451],
                        [121, 160],
                        [193, 475],
                        [204, 408],
                        [265, 391],
                        [314, 467],
                        [181, 292],
                        [319, 376],
                        [9, 90],
                        [275, 359],
                        [208, 484],
                        [158, 348],
                        [136, 199],
                        [28, 334],
                        [232, 457],
                        [355, 381],
                        [3, 110],
                        [182, 326],
                        [70, 238],
                        [30, 461],
                        [384, 497],
                        [232, 383],
                        [359, 486],
                        [387, 408],
                        [197, 363],
                        [48, 91],
                        [277, 499],
                        [271, 382],
                        [9, 100],
                        [11, 129],
                        [67, 454],
                        [34, 472],
                        [166, 390],
                        [94, 159],
                        [191, 497],
                        [194, 274],
                        [157, 489],
                        [201, 259],
                        [89, 178],
                        [300, 450],
                        [266, 415],
                        [225, 423],
                        [193, 267],
                        [211, 250],
                        [42, 158],
                        [295, 407],
                        [10, 497],
                        [62, 294],
                        [128, 227],
                        [80, 335],
                        [138, 408],
                        [84, 481],
                        [7, 409],
                        [172, 267],
                        [309, 352],
                        [12, 429],
                        [130, 233],
                        [334, 403],
                        [200, 472],
                        [0, 469],
                        [291, 446],
                        [302, 392],
                        [192, 340],
                        [87, 309],
                        [147, 189],
                        [412, 426],
                        [153, 169],
                        [377, 383],
                        [0, 172],
                        [83, 390],
                        [248, 382],
                        [49, 86],
                        [44, 335],
                        [154, 232],
                        [17, 486],
                        [167, 403],
                        [51, 189],
                        [109, 249],
                        [208, 246],
                        [233, 304],
                        [77, 476],
                        [153, 476],
                        [132, 395],
                        [247, 451],
                        [91, 242],
                        [66, 133],
                        [189, 296],
                        [253, 348],
                        [281, 406],
                        [105, 207],
                        [201, 340],
                        [93, 458],
                        [273, 322],
                        [98, 348],
                        [41, 237],
                        [235, 465],
                        [449, 468],
                        [436, 467],
                        [249, 271],
                        [324, 368],
                        [17, 34],
                        [72, 381],
                        [295, 412],
                        [375, 399],
                        [94, 389],
                        [222, 337],
                        [353, 477],
                        [374, 489],
                        [150, 323],
                        [67, 408],
                        [44, 340],
                        [204, 458],
                        [31, 77],
                        [201, 360],
                        [68, 383],
                        [67, 198],
                        [251, 295],
                        [60, 476],
                        [79, 104],
                        [56, 58],
                        [74, 195],
                        [253, 421],
                        [192, 422],
                        [215, 223],
                        [42, 488],
                        [230, 306],
                        [213, 414],
                        [144, 241],
                        [207, 224],
                        [57, 376],
                        [17, 424],
                        [211, 382],
                        [155, 442],
                        [13, 374],
                        [309, 404],
                        [181, 183],
                        [274, 319],
                        [84, 314],
                        [207, 422],
                        [125, 129],
                        [193, 323],
                        [207, 427],
                        [80, 381],
                        [423, 497],
                        [284, 462],
                        [181, 194],
                        [189, 498],
                        [136, 214],
                        [222, 358],
                        [56, 132],
                        [84, 138],
                        [161, 188],
                        [353, 467],
                        [42, 291],
                        [153, 346],
                        [11, 149],
                        [44, 391],
                        [37, 56],
                        [132, 413],
                        [39, 107],
                        [26, 420],
                        [394, 454],
                        [128, 401],
                        [158, 459],
                        [105, 229],
                        [95, 356],
                        [299, 348],
                        [229, 312],
                        [222, 360],
                        [43, 261],
                        [57, 166],
                        [303, 379],
                        [119, 241],
                        [116, 210],
                        [91, 319],
                        [106, 394],
                        [236, 404],
                        [411, 466],
                        [217, 319],
                        [138, 275],
                        [245, 392],
                        [128, 308],
                        [315, 363],
                        [341, 359],
                        [205, 230],
                        [201, 305],
                        [44, 384],
                        [305, 318],
                        [105, 143],
                        [484, 486],
                        [40, 209],
                        [30, 216],
                        [15, 60],
                        [0, 236],
                        [192, 355],
                        [404, 407],
                        [142, 192],
                        [377, 462],
                        [103, 444],
                        [281, 479],
                        [95, 227],
                        [177, 363],
                        [85, 406],
                        [223, 351],
                        [31, 42],
                        [272, 428],
                        [302, 393],
                        [396, 480],
                        [102, 311],
                        [168, 229],
                        [332, 478],
                        [18, 25],
                        [84, 281],
                        [126, 148],
                        [46, 82],
                        [325, 436],
                        [79, 445],
                        [73, 157],
                        [293, 476],
                        [222, 423],
                        [37, 65],
                        [214, 351],
                        [79, 212],
                        [121, 142],
                        [403, 496],
                        [301, 349],
                        [263, 415],
                        [245, 284],
                        [172, 310],
                        [379, 394],
                        [323, 484],
                        [152, 177],
                        [208, 392],
                        [79, 394],
                        [182, 296],
                        [122, 454],
                        [186, 222],
                        [176, 413],
                        [206, 418],
                        [403, 437],
                        [22, 274],
                        [11, 284],
                        [9, 153],
                        [375, 438],
                        [10, 40],
                        [172, 348],
                        [255, 422],
                        [13, 335],
                        [131, 266],
                        [99, 330],
                        [144, 400],
                        [179, 442],
                        [237, 271],
                        [104, 483],
                        [262, 422],
                        [0, 487],
                        [137, 316],
                        [57, 406],
                        [186, 306],
                        [316, 418],
                        [70, 348],
                        [295, 410],
                        [320, 459],
                        [394, 452],
                        [223, 293],
                        [71, 273],
                        [179, 256],
                        [68, 142],
                        [231, 294],
                        [75, 329],
                        [370, 409],
                        [163, 364],
                        [93, 245],
                        [285, 326],
                        [125, 152],
                        [9, 136],
                        [300, 327],
                        [171, 441],
                        [160, 180],
                        [364, 497],
                        [385, 447],
                        [314, 491],
                        [138, 416],
                        [289, 359],
                        [93, 140],
                        [161, 164],
                        [73, 367],
                        [41, 225],
                        [81, 411],
                        [215, 292],
                        [193, 258],
                        [78, 347],
                        [55, 244],
                        [17, 268],
                        [481, 489],
                        [84, 211],
                        [145, 460],
                        [3, 5],
                        [97, 292],
                        [167, 226],
                        [27, 402],
                        [353, 427],
                        [287, 315],
                        [231, 404],
                        [17, 367],
                        [19, 460],
                        [276, 390],
                        [323, 366],
                        [446, 457],
                        [237, 430],
                        [251, 315],
                        [6, 238],
                        [172, 328],
                        [235, 251],
                        [19, 374],
                        [255, 295],
                        [129, 400],
                        [158, 393],
                        [289, 335],
                        [106, 180],
                        [91, 146],
                        [368, 382],
                        [222, 400],
                        [46, 153],
                        [26, 104],
                        [111, 432],
                        [377, 399],
                        [198, 212],
                        [9, 181],
                        [136, 478],
                        [142, 270],
                        [79, 200],
                        [265, 467],
                        [292, 346],
                        [222, 450],
                        [166, 204],
                        [304, 397],
                        [284, 316],
                        [63, 492],
                        [28, 420],
                        [143, 265],
                        [195, 389],
                        [133, 436],
                        [121, 455],
                        [447, 459],
                        [17, 49],
                        [259, 445],
                        [135, 175],
                        [30, 210],
                        [360, 479],
                        [308, 444],
                        [138, 142],
                        [77, 380],
                        [138, 169],
                        [75, 484],
                        [198, 270],
                        [163, 315],
                        [22, 301],
                        [30, 344],
                        [203, 454],
                        [15, 146],
                        [296, 467],
                        [209, 342],
                        [116, 381],
                        [174, 179],
                        [255, 274],
                        [258, 299],
                        [97, 488],
                        [73, 493],
                        [321, 445],
                        [45, 170],
                        [24, 399],
                        [420, 478],
                        [259, 416],
                        [3, 210],
                        [58, 190],
                        [91, 396],
                        [322, 397],
                        [40, 83],
                        [12, 190],
                        [13, 171],
                        [58, 250],
                        [25, 345],
                        [144, 388],
                        [73, 110],
                        [54, 339],
                        [122, 141],
                        [232, 315],
                        [114, 460],
                        [292, 494],
                        [394, 434],
                        [6, 216],
                        [208, 311],
                        [127, 348],
                        [318, 408],
                        [346, 436],
                        [344, 383],
                        [56, 61],
                        [159, 322],
                        [95, 244],
                        [53, 301],
                        [167, 207],
                        [239, 396],
                        [350, 442],
                        [27, 462],
                        [369, 452],
                        [188, 264],
                        [183, 333],
                    ],
                ),
                expected=[1, 2, 3],
            ),
        ]
    ),
)
def test_shortest_distance_after_queries(input_data, expected):
    assert shortest_distance_after_queries(*input_data) == expected
