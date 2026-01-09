# Definicja macierzy
matrix = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]

# Zamiana wartości na głównej diagonali na 1
for i in range(len(matrix)):
    matrix[i][i] = 1

# Wyświetlenie macierzy
for row in matrix:
    print(*row)