import random

# działania na liczbach losowych

# Return random integer in range [a, b], including both end points.
print(random.randint(1, 100))  # int od 1 do 100

print(random.randrange(1, 100))  # od int od 1 do 99
print(random.randrange(5))  # od 0 do 4

print(random.random())  # 0.4767382517908657, float od 0 do 0.999999999
print(random.random() * 8)  # 5.4767382517908657, float od 0 do 7.999999999

lista = ["Radek", "Tomek", "Zenek", "Ania", "Kasia"]
print(lista[random.randrange(len(lista))])  # Ania

print(random.choice(lista))  # Ania
