def flatten_2d_to_1d(array_2d):
    return [element for row in array_2d for element in row]

def print_1d_array(array_1d):
    print(*array_1d) # rozpakowanie listy

matrix1 = [
    [2, 3],
    [1, 5]
]

flat1 = flatten_2d_to_1d(matrix1)
print("Macierz 1 jako 1D:")
print_1d_array(flat1)

matrix2 = [
    [5, 0, 3, 7, 5],
    [9, 0, 9, 1, 2]
]

flat2 = flatten_2d_to_1d(matrix2)
print("Macierz 2 jako 1D:")
print_1d_array(flat2)

matrix3 = [
    [2, 1],
    [3, 5],
    [7, 4],
    [2, 6]
]

flat3 = flatten_2d_to_1d(matrix3)
print("Macierz 3 jako 1D:")
print_1d_array(flat3)