# pętla - możliwośc wykonania kodu wielokrotnie
# for - pętla iteracyjna
import random

for i in range(5):  # od 0 do 4
    print(i)

for i in range(20):  # od 0 do 19
    pass  # nic nie rób

print(i)  # 19

for i in range(5, 10):  # od 5 do 9
    print(i)

for _ in range(10):  # niema zmienna
    print("Test podłoga")
    print(_)  # 9

for i in range(5):
    print(i * 2)
    print(i + 2)

print("Jesteś poza pętlą")  # Jesteś poza pętlą
for i in range(10):
    if i % 2 == 0:  # modulo
        print(i, "parzysta")
# 0 parzysta
# 2 parzysta
# 4 parzysta
# 6 parzysta
# 8 parzysta

# lotto na pętle
# wyniki do listy
# 10 losowan
for losowanie in range(10):
    lista_wyn = []
    lista_kule = list(range(1, 50))
    # print(lista_kule)

    for _ in range(6):
        kula = random.choice(lista_kule)
        # print(kula)
        lista_kule.remove(kula)
        lista_wyn.append(kula)

    # print(lista_wyn)
    print(losowanie, lista_wyn)
# [27, 1, 48, 39, 30, 47]

# ctrl / - komentarz
# parzyste do listy

lista_parz = []
for i in range(10):
    if i % 2 == 0:  # modulo
        print(i, "parzysta")
        lista_parz.append(i)

print(lista_parz)  # [0, 2, 4, 6, 8]

# list comprehensions
lista_parz = [j for j in range(10) if j % 2 == 0]
print(lista_parz)  # [0, 2, 4, 6, 8]

# wypisac elementy z listy za pomoca for
for i in range(len(lista_parz)):  # pod i podtsawia index
    print(lista_parz[i])

for c in lista_parz:  # pod c podstawia element
    print(c)

lista_nazwy = ["Ala", "Tomek", "Zenek", "Basia"]

for p in lista_nazwy:
    print(p)
# Ala
# Tomek
# Zenek
# Basia

# 0 Ala
for p in lista_nazwy:
    print(lista_nazwy.index(p), p)
# 0 Ala
# 1 Tomek
# 2 Zenek
# 3 Basia

for i in range(len(lista_nazwy)):  # pod i podtsawia index
    print(i, lista_nazwy[i])
# 0 Ala
# 1 Tomek
# 2 Zenek
# 3 Basia

# enemurate() - numeruje i zwraca numer i element kolekcji
for p in enumerate(lista_nazwy):
    print(p)
# (0, 'Ala')
# (1, 'Tomek')
# (2, 'Zenek')
# (3, 'Basia') -> 3, Basia
a, b = (2, 'Zenek')
print(a, b)

for i, o in enumerate(lista_nazwy):
    print(i, o)
# 0 Ala
# 1 Tomek
# 2 Zenek
# 3 Basia

for i, o in enumerate(lista_nazwy, start=1):
    print(i, o)
# 1 Ala
# 2 Tomek
# 3 Zenek
# 4 Basia

for i in range(-10, 0):
    print(i)

for i in range(-10, 0, 2):  # (start, stop, krok)
    print(i)

for i in range(10, 0, -2):
    print(i)

lista_nazwy = ["Ala", "Tomek", "Zenek", "Basia"]
# lista_nazwy = ["Ala", "Tomek", "Zenek", "Basia", "Marta"]
# IndexError: list index out of range dla różnych długosci list
wiek = [24, 18, 34, 37]

# # Ala 24
# for i in range(len(lista_nazwy)):
#     print(lista_nazwy[i], wiek[i])
# # Ala 24
# # Tomek 18
# # Zenek 34
# # Basia 37

# zip() - łaczy kolekcji
for i in zip(lista_nazwy, wiek):
    print(i)
# ('Ala', 24)
# ('Tomek', 18)
# ('Zenek', 34)
# ('Basia', 37)

for o, w in zip(lista_nazwy, wiek):
    print(o, w)
# Ala 24
# Tomek 18
# Zenek 34
# Basia 37

# 0 Ala 24
for i in enumerate(zip(lista_nazwy, wiek)):
    print(i)
# (0, ('Ala', 24))
# (1, ('Tomek', 18))
# (2, ('Zenek', 34))
# (3, ('Basia', 37))
a, b = (0, ('Ala', 24))
print(a, b)
c, d = ('Ala', 24)
print(c, d)
a, (c, d) = (1, ('Tomek', 18))
print(a, c, d)  # 1 Tomek 18

# lista_nazwy = ["Ala", "Tomek", "Zenek", "Basia"]
lista_nazwy = ["Ala", "Tomek", "Zenek", "Basia", "Marta"]
# IndexError: list index out of range dla różnych długosci list
wiek = [24, 18, 34, 37]
for i, (o, w) in enumerate(zip(lista_nazwy, wiek)):
# for i, (o, w) in enumerate(zip(lista_nazwy, wiek, strict=True)):
    # ValueError: zip() argument 2 is shorter than argument 1
    print(i, o, w)
# 0 Ala 24
# 1 Tomek 18
# 2 Zenek 34
# 3 Basia 37
