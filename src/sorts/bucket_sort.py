from tasks.src.sorts import insert_sort


def bucket_sort(array):
    bucket_size = 10
    buckets = [[] for _ in range(10)]

    value_multiplier = 1 / bucket_size

    for value in array:
        buckets[int(value * value_multiplier)].append(value)

    for i in range(bucket_size):
        insert_sort(buckets[i])

    return [value for bucket in buckets for value in bucket]
