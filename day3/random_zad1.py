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

lista_kule = list(range(1, 50))
print(lista_kule)

kula = random.choice(lista_kule)
print(kula)
lista_kule.remove(kula)

print(random.choices(lista_kule, k=6))  # [20, 24, 36, 36, 17, 8], z powtórzeniami
print(random.sample(lista_kule, k=6))  # [2, 22, 10, 17, 40, 44], bez powtórzeń
print(random.sample(lista_kule, 6))  # [2, 22, 10, 17, 40, 44], bez powtórzeń
# [20, 19, 43, 30, 45, 48]
# [43, 49, 4, 11, 22, 37]
