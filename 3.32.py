array = [
    [1, 2, 3, 4, 5], 
    [6, 7, 8, 9, 10], 
    [11, 12, 13, 14, 15] 
]

print("Tablica przed zamianą wierszy:")
for row in array:
    print(row)

array[0], array[-1] = array[-1], array[0]

print("\nTablica po zamianie wierszy:")
for row in array:
    print(row)