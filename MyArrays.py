# MyArrays.py
def second_largest(array):
    # Znalezienie największej i drugiej największej liczby bez użycia wbudowanych funkcji
    if len(array) < 2:
        return None
    largest = array[0] if array[0] > array[1] else array[1]
    second = array[1] if array[0] > array[1] else array[0]
    for num in array[2:]:
        if num > largest:
            second = largest
            largest = num
        elif num > second and num != largest:
            second = num
    return second

def difference_max_min(array):
    # Znalezienie różnicy między największą a najmniejszą liczbą
    maximum = array[0]
    minimum = array[0]
    for num in array:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num
    return maximum - minimum

def median(array):
    # Sortowanie tablicy metodą bąbelkową
    arr = array.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    mid = n // 2
    if n % 2 == 1:
        return arr[mid]  # mediana dla nieparzystej liczby elementów
    else:
        return (arr[mid-1] + arr[mid]) / 2  # mediana dla parzystej liczby elementów

def min_max_array(array):
    # Zwraca listę [min, max]
    minimum = array[0]
    maximum = array[0]
    for num in array:
        if num < minimum:
            minimum = num
        if num > maximum:
            maximum = num
    return [minimum, maximum]

def array_to_string(array):
    # Zwraca elementy jako string oddzielony '-'
    result = ""
    for i in range(len(array)):
        result += str(array[i])
        if i != len(array)-1:
            result += "-"
    return result