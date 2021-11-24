def get_value_by_rank(value, multiplier):
    value_by_rank = value // multiplier
    return value_by_rank % 10


def sort_by_multiplier(array, multiplier):
    result = [None for _ in range(len(array))]
    counter = [0 for _ in range(10)]

    for value in array:
        counter[get_value_by_rank(value, multiplier)] += 1

    for i in range(1, len(counter)):
        counter[i] += counter[i - 1]

    for value in reversed(array):
        counter_index = get_value_by_rank(value, multiplier)
        result_index = counter[counter_index]
        counter[counter_index] -= 1

        result[result_index - 1] = value

    for i in range(len(array)):
        array[i] = result[i]


def radix_sort(array):
    max_value = max(array)

    multiplier = 1
    while max_value // multiplier > 0:
        sort_by_multiplier(array, multiplier)
        multiplier *= 10
