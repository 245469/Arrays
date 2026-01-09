###
# Prints some array elements
#
arr = [2, 3, 7, 5, 4]

# cała tablica
print(arr)

# liczba elementów
print('Number of elements', len(arr))

# pierwsza wartość
print('First value', arr[0])

# druga wartość
print('Second value', arr[1])

# ostatnia wartość (bez indeksów ujemnych)
print('Last value', arr[len(arr) - 1])

# przedostatnia wartość (bez indeksów ujemnych)
print('Last but one value', arr[len(arr) - 2])

# suma pierwszej i ostatniej wartości
print('Sum of first and last value', arr[0] + arr[len(arr) - 1])

# wartość środkowa
middle_index = len(arr) // 2
print('Middle value', arr[middle_index])

# wszystkie wartości oddzielone spacją (pętla)
print('All values:', end=' ')
for value in arr:
    print(value, end=' ')
