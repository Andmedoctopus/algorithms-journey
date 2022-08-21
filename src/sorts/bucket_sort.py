from src.sorts.insert_sort import insert_sort


def get_value_multiplier(array):
    multipler = 1
    max_value = max(array)
    while max_value // multipler != 0:
        multipler *= 10
    return multipler


def bucket_sort(array):
    bucket_count = 10
    multiplier = get_value_multiplier(array)
    buckets = [[] for _ in range(bucket_count)]

    for value in array:
        bucket_index = int(value / multiplier * 10)
        buckets[bucket_index].append(value)

    for bucket in buckets:
        insert_sort(bucket)

    return [value for bucket in buckets for value in bucket]
