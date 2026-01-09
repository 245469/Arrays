import math        
import matplotlib.pyplot as plt

angles = list(range(0, 361)) # Tworzymy listę kątów od 0 do 360 stopni

# math.sin() przyjmuje radiany, więc używamy math.radians() do konwersji stopni na radiany
sin_values = [math.sin(math.radians(angle)) for angle in angles]

plt.plot(angles, sin_values, label='y = sin(x)')  # plot( ) rysuje wykres
plt.xlabel('Kąt (stopnie)') # Ustawiamy podpis osi X 
plt.ylabel('sin(x)') # Ustawiamy podpis osi Y
plt.title('Wykres funkcji y = sin(x)') # Dodajemy tytuł wykresu
plt.grid(True) # Włączamy siatkę na wykresie
plt.legend() # Dodajemy legendę pokazującą, co przedstawia wykres
plt.show() # Wyświetlamy wykres