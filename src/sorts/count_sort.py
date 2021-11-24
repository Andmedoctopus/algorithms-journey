def count_sort(array):
    counter = [0 for _ in range(max(array) + 1)]
    result = [None for _ in array]

    for value in array:
        counter[value] += 1

    for i in range(1, len(counter)):
        counter[i] = counter[i] + counter[i - 1]

    for i in range(len(array) - 1, -1, -1):
        value = array[i]

        result_index = counter[value]
        counter[value] -= 1

        result[result_index - 1] = value

    return result

