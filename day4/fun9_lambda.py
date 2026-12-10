# funkcja lambda
# skrócony zapis funkcji
# lambda zawsze zwraca wynik - return
# funkcja anonimowa

def odejmij(a, b):
    return a - b


print(odejmij(6, 90))  # -84

odejmij2 = lambda a, b: a - b
print(odejmij2(6, 90))  # -84

# przerobic na lambdę
dzielenie = lambda a, b: a / b

wiek = lambda x: "dziecko" if x < 10 else ("nastolatek" if x < 18 else "dorosły")
print(wiek(9))  # dziecko
print(wiek(10))  # nastolatek
print(wiek(17))  # nastolatek
print(wiek(18))  # dorosły
print(wiek(25))  # dorosły

# mapowanie danych
lista = [1, 2, 14, 24, 50, 67, 80, 100, 200, 500]

# stworzyc listę z elementów tej listy pomnożone przez 2
l1 = []
for i in lista:
    l1.append(i * 2)
print(l1)
# [2, 4, 28, 48, 100, 134, 160, 200, 400, 1000]

l2 = [i * 2 for i in lista]
print(l2)


# [2, 4, 28, 48, 100, 134, 160, 200, 400, 1000]

def zmien(x):
    return x * 2


l3 = []
for i in lista:
    l3.append(zmien(i))

print(l3)
# [2, 4, 28, 48, 100, 134, 160, 200, 400, 1000]

#  map() - wykonuje funkcję dla kazdego elelemntu kolekcji
# funkcje wyższego rzędu - jako argument przyjmuje inną funkcję

print(f"Zastosowanie map(): {list(map(zmien, lista))}")
# Zastosowanie map(): [2, 4, 28, 48, 100, 134, 160, 200, 400, 1000]

# lambda jako funkcja anonimowa
# użycie w miejscu dekalracji
print(f"Zastosowanie map(): {list(map(lambda x: x * 2, lista))}")
print(f"Zastosowanie map(): {list(map(lambda x: x * 3, lista))}")
print(f"Zastosowanie map(): {list(map(lambda x: x * 4, lista))}")
print(f"Zastosowanie map(): {list(map(lambda x: x * 5, lista))}")
# Zastosowanie map(): [2, 4, 28, 48, 100, 134, 160, 200, 400, 1000]
# Zastosowanie map(): [3, 6, 42, 72, 150, 201, 240, 300, 600, 1500]
# Zastosowanie map(): [4, 8, 56, 96, 200, 268, 320, 400, 800, 2000]
# Zastosowanie map(): [5, 10, 70, 120, 250, 335, 400, 500, 1000, 2500]

# filtrowanie danych
l4 = []
for i in lista:
    if i < 3:
        l4.append(i)
print(l4)  # [1, 2]

# filter()
print(f"Zastosowanie filter(): {list(filter(lambda x: x < 3, lista))}")  # Zastosowanie filter(): [1, 2]
print(f"Zastosowanie filter(): {list(filter(lambda x: x > 3, lista))}")
print(f"Zastosowanie filter(): {list(filter(lambda x: x < 150, lista))}")
print(f"Zastosowanie filter(): {list(filter(lambda x: x < 58, lista))}")
# Zastosowanie filter(): [14, 24, 50, 67, 80, 100, 200, 500]
# Zastosowanie filter(): [1, 2, 14, 24, 50, 67, 80, 100]
# Zastosowanie filter(): [1, 2, 14, 24, 50]

# x > 3 i x < 140
print(f"Zastosowanie filter(): {list(filter(lambda x: x > 3 and x < 140, lista))}")
print(f"Zastosowanie filter(): {list(filter(lambda x: 3 < x < 140, lista))}")
# Zastosowanie filter(): [14, 24, 50, 67, 80, 100]
# Zastosowanie filter(): [14, 24, 50, 67, 80, 100]

# reduce()

slowa = ["kot", 'samochód', 'pies', "dom"]
wynik = sorted(slowa)  # sortowanie wg alfabetu
print(wynik)  # ['dom', 'kot', 'pies', 'samochód']
wynik_len = sorted(slowa, key=lambda x: len(x))  # sortowanie wg długości
print(wynik_len)  # ['kot', 'dom', 'pies', 'samochód']
