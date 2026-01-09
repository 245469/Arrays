# Definicja funkcji compare
def compare(array1, array2):
    if len(array1) != len(array2):  # jeśli długości różne, tablice nie są takie same
        return False
    for i in range(len(array1)):
        if array1[i] != array2[i]:  # jeśli którykolwiek element różni się, tablice nie są takie same
            return False
    return True  # jeśli przeszły wszystkie sprawdzenia, tablice są takie same

# Lista par tablic do porównania
arrays_to_compare = [
    (["water","book","sky"], ["water","book","sky"]),
    ([True, False], [True, False, True]),
    ([5, 3, 1], [5, 3, 1]),
    ([3, 2, 1], [3, 2])
]

# Iteracja i porównanie
for array1, array2 in arrays_to_compare:
    print("Array1:", *array1)
    print("Array2:", *array2)
    if compare(array1, array2):
        print("Comparison: arrays are the same\n")
    else:
        print("Comparison: arrays are different\n")