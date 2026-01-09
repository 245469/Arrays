# Definicja tablicy
array = [2, 3, 2, 5, 8, 1, 9, 8]

# Wyświetlenie oryginalnej tablicy
print("Tablica:", *array)

# Lista do przechowywania unikalnych elementów
unique_elements = []

# Sprawdzanie unikalności
for num in array:
    if array.count(num) == 1:  # jeśli liczba występuje tylko raz
        unique_elements.append(num)

# Wyświetlenie elementów unikalnych
print("Elementy unikalne:", *unique_elements)
