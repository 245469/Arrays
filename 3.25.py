import matplotlib.pyplot as plt

x = []
y = []

# Tworzymy wartości x od -100 do 100
for n in range(-100, 101):
    x.append(n)

# Tworzymy wartości y dla funkcji f(x) = x^2 - 3
for n in x:
    y.append(n**2 - 3)

# Rysujemy wykres
plt.plot(x, y)
plt.title("Wykres funkcji f(x) = x^2 - 3")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.show()