numbers = [8, 2, 5, 1, 9]
print("Tablica:", *numbers)

# Obliczenie drugiej potęgi każdego elementu
squared_numbers = []
for num in numbers:
    squared_numbers.append(num ** 2)

print("2. potęga:", *squared_numbers)