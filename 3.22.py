import random 

def rand_elem(array):
    index = random.randint(0, len(array)-1)  # losowy indeks
    return array[index]

my_array = [10, 20, 30, 40, 50]

print("Losowe elementy:")
for _ in range(5):  # wypiszemy 5 losowych elementów
    print(rand_elem(my_array))