# fun2 - funkcje zwraccające wynik
# kończy się słówkiem return

a = 9
b = 98


def dodaj():
    return a + b


print(dodaj())  # 107

wynik = dodaj()
print("Wynik:", wynik)  # Wynik: 107


# funkcja odejmij, z trzema arg domyslnymi
def odejmij(a=0, b=0, c=0):
    return a - b - c


print(odejmij())
print(odejmij(1))
print(odejmij(1, 2))
print(odejmij(1, 2, 3))
# 0
# 1
# -1
# -4
print(odejmij(c=9, b=9, a=7))  # -11


def dzielenie(a, b):
    return a / b


zm = dzielenie(9, 3)
print(type(zm))  # <class 'float'> 3.0

if zm == 3:
    print("Ok")  # Ok

print(dodaj() + odejmij(5, 90))  # 22
