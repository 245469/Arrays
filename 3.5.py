numbers = [15, 8, 31, 47, 2, 19]
print("Tablica:", *numbers)

total = 0
for num in numbers:
    total += num

average = total / len(numbers)

print("Średnia arytmetyczna:", round(average, 2))