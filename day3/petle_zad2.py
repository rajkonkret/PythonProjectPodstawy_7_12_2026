dictionary = {'imie': "Radek", 'nazwisko': "Kowalski"}
print(type(dictionary))  # <class 'dict'>, słownik

# klucz, wartośc, pary

# wypisze klucze
for i in dictionary:
    print(i)
# imie
# nazwisko

for i in dictionary.keys():
    print(i)
# imie
# nazwisko


# wartości
for i in dictionary.values():
    print(i)
# Radek
# Kowalski

# pary
for i in dictionary.items():
    print(i)
# ('imie', 'Radek')
# ('nazwisko', 'Kowalski')

for k, v in dictionary.items():
    print(k, "<=>", v)
# imie <=> Radek
# nazwisko <=> Kowalski

for k, v in dictionary.items():
    print(k, v, sep=" <=> ")
# imie <=> Radek
# nazwisko <=> Kowalski

for k, v in dictionary.items():
    print(k, v, sep=" <=> ", end=" | ")
# imie <=> Radek | nazwisko <=> Kowalski |

print("Radek")  # imie <=> Radek | nazwisko <=> Kowalski | Radek
print("Nowa linia")
# imie <=> Radek | nazwisko <=> Kowalski | Radek
# Nowa linia

pol_ang = {"pies": "dog", "kot": "cat", "dach": "roof"}

# ang_pol
ang_pol = {}  # pusty słownik
for k, v in pol_ang.items():
    ang_pol[v] = k
print(ang_pol)  # {'dog': 'pies', 'cat': 'kot', 'roof': 'dach'}

# dict comprehensions
print({v: k for k, v in pol_ang.items()})
# {'dog': 'pies', 'cat': 'kot', 'roof': 'dach'}
