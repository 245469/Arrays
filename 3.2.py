# Definicja tablicy
numbers = [15, 8, 31, 47, 2, 19]

# Wyświetlenie oryginalnej tablicy
print("istniejąca tablica:", *numbers)

# Tworzenie odwróconej tablicy za pomocą pętli
reversed_numbers = []
i = len(numbers) - 1

while i >= 0:
    reversed_numbers.append(numbers[i])
    i -= 1

# Wyświetlenie odwróconej tablicy
print("odwrócona tablica:", *reversed_numbers)