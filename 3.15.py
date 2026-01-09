# Definicja krotki
my_tuple = (10, 20, 30, 40, 50)

# Wyświetlenie oryginalnej krotki
print("Tuple:", end=' ')
print(*my_tuple, sep=',')

# Wyświetlenie krotki w odwrotnej kolejności
print("Reverse order:", end=' ')
print(*my_tuple[::-1], sep=',')
