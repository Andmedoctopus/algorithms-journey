def calculate_count_index(value, rank):
    return value // rank % 10


def sort_by_rank(array, rank):
    count_array = [0 for _ in range(10)]
    result = [None for _ in range(len(array))]

    for value in array:
        count_array[calculate_count_index(value, rank)] += 1

    for i in range(1, len(count_array)):
        count_array[i] = count_array[i] + count_array[i - 1]

    for value in reversed(array):
        count_index = calculate_count_index(value, rank)
        result_index = count_array[count_index] - 1

        result[result_index] = value
        count_array[count_index] -= 1

    return result


def radix_sort(array):
    multiplier = 1
    max_value = max(array)

    while max_value // multiplier > 0:
        array = sort_by_rank(array, multiplier)
        multiplier *= 10

    return array
