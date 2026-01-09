array = [[0]*5 for _ in range(5)]

for i in range(5):           # przechodzimy po wierszach (i od 0 do 4)
    for j in range(5):       # przechodzimy po kolumnach (j od 0 do 4)
        array[i][j] = (i+1) * (j+1)  # mnożymy numer wiersza i kolumny (zaczynając od 1)

for row in array:
    for value in row:
        print(f"{value:2}", end=' ')
    print()