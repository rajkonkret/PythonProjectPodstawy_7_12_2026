# instrukcje warunkowe
# instrukcje sterowania przpływem programu

# if
# w zależności od warunku wykona jeden lub drugi blok program
# wyrażenie warunkowe musi zwrócic bool (True lub False)

odp = True

if odp: print("Test")
# Test

if odp:
    # blok programu gdy warunek spełniony
    print("Test")
# Test

# debugger - narzędzie do wykonywania kodu krok po kroku
# pułapka - miejsce zatrzymania programu
# odp = False
if odp:
    print("Brawo")
    print("Brawo")
    print("Brawo")
    print("Brawo")
    print("Brawo")
    print("Brawo")

print('Dalsza cześć programu')
# Brawo
# Brawo
# Brawo
# Brawo
# Brawo
# Brawo
# Dalsza cześć programu

odp = "Radek"
print(bool(odp))  # True

if odp:
    print("Działa")
# Działa

if odp == "Radek":
    print("Jestem Radek")
else:
    print("To nie Radek")
# Jestem Radek


odp = "Tomek"

if odp == "Radek":
    print("Jestem Radek")
elif odp == "Tomek":
    print("Jestem Tomek")
else:
    print("Inny")
# Jestem Tomek

odp = 0
if odp:
    print("True")
else:
    print("False")
# False

# pobieramy od użytkownika liczbę od 0 do 100
# jeśli wynik wynosi 90 i więcej -> bardzo dobry
# jesli od 60 do 90 -> egzamin zdany
# jesli ponizej -> egzamin niezdany
#
# punkty = int(input("Podaj liczbe punktów: "))
#
# if 90 <= punkty <= 100:
#     print("Bardzo dobry")
# elif 60 <= punkty < 90:
#     print("egzamin zdany")
# else:
#     print("egzamin niezdany")
# # Podaj liczbe punktów: 59
# # egzamin niezdany

a = "Radek"
# jezeli długosc tekstu wieksza niz 3 wypisac:
"Długość wynosi: ..., więcej niż 3."

if len(a) > 3:
    print("Długość wynosi:", len(a), "więcej niż 3.")
# Długość wynosi: 5 więcej niż 3.

n = len(a)
if n > 3:
    # print("Długość wynosi:", n, "więcej niż 3.")
    print(f"Długość wynosi: {n}, więcej niż 3.")
# Długość wynosi: 5, więcej niż 3.

# walrus operator, operator morsa
if (n := len(a)) > 3:
    # print("Długość wynosi:", n, "więcej niż 3.")
    print(f"Długość wynosi: {n}, więcej niż 3.")
# Długość wynosi: 5, więcej niż 3.

# pobrac zarobki
# jsli zarobki mniejsze niz 10000 podatek 0%,
# dla pozostałych 90%
# wypisać obliczony podatek

# 20% od 10000 do 39999
# 40% od 40000 do 99999
# zarobki = int(input("Podaj zarobki: "))
# poatek = 0
# if zarobki < 10_000:
#     podatek = 0
# elif zarobki < 40_000:
#     podatek = 0.2
# elif zarobki < 100_000:
#     podatek = 0.4
# else:
#     podatek = 0.9
#
# print(f"Podatek wynosi: {zarobki * podatek} pln.")

sum_zam = 150
if sum_zam > 100:
    rabat = 25
else:
    rabat = 0

print("Rabat wynosi:", rabat)  # Rabat wynosi: 25

# operator warunkowy
rabat = 25 if sum_zam > 100 else 0
print("Rabat wynosi:", rabat)  # Rabat wynosi: 25

# napisac test z...
# try pytania
# punktacja

# spam += 1    spam = spam + 1
# spam -= 1    spam = spam - 1
# spam *= 1    spam = spam * 1
# spam /= 1    spam = spam / 1
# spam %= 1    spam = spam % 1
# punkty = 0
#
# odp = input("Podaj Stolicę Francji:")
# if odp.strip().casefold() == "Paryż".casefold():
#     print("Odpowiedź prawidłowa")
#     # punkty = punkty + 1
#     punkty += 1
# else:
#     print("Błąd")
#
# odp = input("Kto drużyna wygrała Mundial 2026: ")
# if odp.strip().casefold() == "Hiszpania".casefold():
#     print("Odpowiedź prawidłowa")
#     # punkty = punkty + 1
#     punkty += 1
# else:
#     print("Błąd")
#
# odp = input("Jaki Król jest na banknocie 200zł: ")
# if odp.strip().casefold() == "Zygmunt".casefold():
#     print("Odpowiedź prawidłowa")
#     # punkty = punkty + 1
#     punkty += 1
# else:
#     print("Błąd")
#
# print("Punkty:", punkty)

typ_systemu = "email"
error = "error"
lista_b = []  # pusta lista

if typ_systemu == "console":
    print("Stało się coś straznego!")
elif typ_systemu == "email":
    print("System email")
    if error == "medium":
        lista_b.append("Ostrzeżenie")
    elif error == "error":
        lista_b.append("Krytyczny")
else:
    print("inny")

print(lista_b)
# System email
# ['Krytyczny']
