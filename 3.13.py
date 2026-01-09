def occurs(number, array):
    for num in array:
        if num == number:
            return True
    return False

array = [15, 38, 7, 23, 14]

number = int(input("Podaj liczbę: "))

print("Tablica:", *array)

if occurs(number, array):
    print(f"Wynik: liczba {number} występuje w tablicy")
else:
    print(f"Wynik: liczba {number} nie występuje w tablicy")