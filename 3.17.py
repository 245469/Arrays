my_tuple = (50, 20, 40, 50, 30, 50)

value = int(input("Podaj wartość do zliczenia: "))

count = 0
for num in my_tuple:
    if num == value:
        count += 1
print("Tuple:", end=' ')
print(*my_tuple, sep=',')
print("Value:", value)
print("Number of occurrences:", count)