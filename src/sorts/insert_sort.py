def insert_sort(mass):
    for main_index in range(1, len(mass)):
        insert_val = mass[main_index]

        shift_index = main_index - 1

        while shift_index >= 0 and mass[shift_index] > insert_val:
            """
            shift_index = 1
             0  1
            [5, 4]
             0  1
            [5, 5]
            """
            mass[shift_index + 1] = mass[shift_index]
            shift_index -= 1
        mass[shift_index + 1] = insert_val
