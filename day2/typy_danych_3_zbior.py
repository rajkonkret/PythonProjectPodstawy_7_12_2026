# zbior (set) - przechowuje unikalne wrtosci
# nie zachowuje kolejności
# nie ma indeksu
# hashowany

lista = [44, 55, 66, 777, 33, 22, 11, 33, 11, 777]
zbior = set(lista)  # rzutowanie na zbiór
print(type(zbior))  # <class 'set'>
print(zbior)  # {33, 66, 777, 11, 44, 22, 55}

# sorted()
sortowanie = sorted(zbior)  # zwróćiło listę
print(sortowanie)  # [11, 22, 33, 44, 55, 66, 777]

# pusty zbiór
zb2 = set()  # tylko i wyłacznie słowkiem set()
print(zb2)  # set()
print(type(zb2))  # <class 'set'>

# dodanie lementu do zbioru
zbior.add(33)
zbior.add(33)
zbior.add(33)
zbior.add(24)
zbior.add(18)
zbior.add(25)
zbior.add(33)
zbior.add(33)
zbior.add(33)
zbior.add(24)
zbior.add(33)
print(zbior)  # {33, 66, 777, 11, 44, 18, 22, 55, 24, 25}

# usunięcie elementu ze zbioru
zbior.remove(55)
print(zbior)  # {33, 66, 777, 11, 44, 18, 22, 24, 25}

# pop() - usunięcie pierwszego
print(zbior.pop())  # 33
print(zbior)  # {66, 777, 11, 44, 18, 22, 24, 25}

zmienna = zbior.pop()
print(f"Zmienna: {zmienna}")  # Zmienna: 66
print("Zmienna:", zmienna)  # Zmienna: 66

zbior_2 = {667, 11, 44, 12.34, 18, 52, 667, 62}
print(zbior_2)  # {18, 667, 52, 11, 44, 12.34, 62}
print(type(zbior_2))  # <class 'set'>

# operacje na zbiorach

# suma zbiorów, zwracają nowy zbiór
print(zbior | zbior_2)
print(zbior.union(zbior_2))
# {777, 11, 44, 12.34, 18, 52, 22, 24, 25, 667, 62}
# {777, 11, 44, 12.34, 18, 52, 22, 24, 25, 667, 62}

# część wspólna zbiorów
print(zbior & zbior_2)
print(zbior.intersection(zbior_2))
# {18, 11, 44}
# {18, 11, 44}

# różnica zbiorów
print(zbior - zbior_2)
print(zbior.difference(zbior_2))
# {24, 777, 22, 25}
# {24, 777, 22, 25}

# zmienia bazowy
zbior.update(zbior_2)
print(zbior)  # {777, 11, 44, 12.34, 18, 52, 22, 24, 25, 667, 62}

# krotke, liste
krotka = tuple(zbior)
print(krotka)
# (777, 11, 44, 12.34, 18, 52, 22, 24, 25, 667, 62)

lista = list(zbior)
print(lista)
# [777, 11, 44, 12.34, 18, 52, 22, 24, 25, 667, 62]

# in
# sprawdzenie czy element istnieje w kolekcji

print(667 in lista)  # True
print(667 in krotka)  # True
print(667 in zbior)  # True
print(677 in zbior)  # False
