def identity_matrix(n):
    # Tworzymy listę n wierszy, każdy wiersz to lista n elementów
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]

# Funkcja do drukowania 2D array w formie wierszy i kolumn
def print_2d_array(array):
    for row in array:
        print(' '.join(str(x) for x in row))
    print()

sizes = [3, 5, 8]

for size in sizes:
    mat = identity_matrix(size)
    print(f"Macierz jednostkowa {size}x{size}:")
    print_2d_array(mat)