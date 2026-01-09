# Przykładowe tablice
array1 = [2, 5, 7]
array2 = [1, 2, 3, 5, 7, 9]

# Sprawdzenie, czy array1 jest podzbiorem array2
is_subset = True  # zakładamy, że jest podzbiorem
for elem in array1:
    if elem not in array2:
        is_subset = False
        break

# Wyświetlenie wyniku
print("Array1:", *array1)
print("Array2:", *array2)
if is_subset:
    print("Array1 is a subset of Array2")
else:
    print("Array1 is NOT a subset of Array2")