numbers = [34, 7, 19, 4, 21, 8]

count = 0
i = 0

while i < len(numbers):
    if numbers[i] % 2 == 0:
        count += 1
    i += 1

print("Liczba parzystych liczb:", count)