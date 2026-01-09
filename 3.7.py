names = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]

print("Imiona:", *names)

longest_name = names[0]

for name in names:
    if len(name) > len(longest_name):
        longest_name = name

print("Najdłuższe imię:", longest_name)