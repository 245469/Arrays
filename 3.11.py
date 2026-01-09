# Definicja funkcji bubblesort
def bubblesort(array):
    n = len(array)
    # Algorytm Bubble Sort
    for i in range(n):
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                # Zamiana miejscami
                array[j], array[j + 1] = array[j + 1], array[j]
    return array

# Przykładowe tablice do sortowania
arrays_to_sort = [
    [5, 2, 9, 1, 5, 6],
    [34, 12, 24, 9, 5],
    [3, 7, 2, 8, 1]
]

# Iteracja i sortowanie tablic
for arr in arrays_to_sort:
    print("Original array:", *arr)
    sorted_arr = bubblesort(arr.copy())  # kopiujemy tablicę, żeby nie nadpisywać oryginału
    print("Sorted array:  ", *sorted_arr, "\n")