def transpose_matrix(m):
    return [list(row) for row in zip(*m)] # *m rozpakowuje listę wierszy, zip łączy elementy z tych list po indeksach czyli nowe wiersze transponowanej maciery

def print_2d_array(array):
    for row in array:
        print(*row) # * rozpakowuje listę wiersza na pojedyncze elementy
    print()

matrix1 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

matrix2 = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 0]
]

matrix3 = [
    [5, 6, 7, 8]
]

print("Macierz 1 transponowana:")
print_2d_array(transpose_matrix(matrix1))

print("Macierz 2 transponowana:")
print_2d_array(transpose_matrix(matrix2))

print("Macierz 3 transponowana:")
print_2d_array(transpose_matrix(matrix3))