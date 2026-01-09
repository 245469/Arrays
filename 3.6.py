numbers = [15, 8, 31, 47, 2, 19]
print("Tablica:", *numbers)

total = 0
i = 0

while i < len(numbers):
    total += numbers[i]
    i += 1

average = total / len(numbers)

print("Średnia arytmetyczna:", round(average, 2))