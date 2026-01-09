###
# Modifies array values
#
arr = [1, 2, 3, 4, 5]

# początkowa tablica
print('Array:', arr)

# odejmij 1 od pierwszego elementu
arr[0] = arr[0] - 1
print('Array:', arr)

# zwiększ ostatni element o 4
arr[len(arr) - 1] = arr[len(arr) - 1] + 4
print('Array:', arr)

# pomnóż środkowy element przez 2
middle_index = len(arr) // 2
arr[middle_index] = arr[middle_index] * 2
print('Array:', arr)
 