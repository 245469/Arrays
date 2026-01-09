# Definicja tablicy
arr = [7, 9, 2, 4, 5, 6]

# Listy na liczby parzyste i nieparzyste
even_numbers = []
odd_numbers = []

# Oddzielenie liczb
for num in arr:
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

# Połączenie list: najpierw parzyste, potem nieparzyste
arr = even_numbers + odd_numbers

# Wyświetlenie wyniku
print(arr)