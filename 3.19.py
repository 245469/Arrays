numbers = [3.5, 7.2, 1.8, 9.0, 4.4, 6.1]

value = float(input("Podaj wartość: "))

count = 0
for num in numbers:
    if num > value:
        count += 1

print("Tablica:", *numbers)
print(f"Liczba elementów większych od {value}:", count)