array = [
    [-38, 19], 
    [5, 40], 
    [-7, 11], 
    [29, 16]
    ]

min_value = array[0][0]
max_value = array[0][0]

min_pos = (0, 0)
max_pos = (0, 0)

for i, row in enumerate(array):      # i to numer wiersza
    for j, value in enumerate(row):  # j to numer kolumny
        if value < min_value:
            min_value = value
            min_pos = (i, j)  # zapisujemy pozycję najmniejszej wartości
        if value > max_value:
            max_value = value
            max_pos = (i, j)  # zapisujemy pozycję największej wartości

print(f"Najmniejsza wartość: {min_value}, znajduje się w wierszu {min_pos[0]} i kolumnie {min_pos[1]}")
print(f"Największa wartość: {max_value}, znajduje się w wierszu {max_pos[0]} i kolumnie {max_pos[1]}")