def check_if_n_and_its_double_exists(arr: list[int]) -> bool:
    doubled = set()
    seen = set()
    for value in arr:
        double = value * 2
        if value == 0 and value in seen:
            return True
        if (double in doubled or value in doubled) and value not in seen:
            return True
        seen.add(value)
        doubled.add(double)
        doubled.add(value)
    return False
