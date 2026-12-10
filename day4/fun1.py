# funkcja - wydzielony fragment programu, mozna wywołać w dowolnym momencie
# funkcja musi byc najpierw zadekalrowana
# wywołanie funkcji uruchamia funkcje

a = 6
b = 8


# funkcje niezwracające wyniku
# deklaracja funkcji
def dodaj():
    print(a + b)  # wypisz


# wywołanie funkcji
dodaj()  # 14


def dodaj2(a, b):  # a, b - obowiązkowe argumenty
    print(a + b)


# dodaj2()  # TypeError: dodaj2() missing 2 required positional arguments: 'a' and 'b'
dodaj2(5, 9)  # 14


# ominięcie problemu braku przeciążania funkcji liczbą argumentów
def odejmij(a, b, c=0):  # c - argumet o wartości domyślnej
    print(a - b - c)


# argumenty pozycyjne
odejmij(1, 2)  # -1
odejmij(1, 2, 3)  # -4

# argumenty po nazwie
odejmij(b=9, a=87)  # 78
odejmij(c=76, b=9, a=87)  # 2

# mieszane
odejmij(1, 2, c=89)  # -90

# odejmij(a=1, 2, 89)  # -90, SyntaxError: positional argument follows keyword argument

# print(dodaj() + dodaj2(5, 90))
# TypeError: unsupported operand type(s) for +: 'NoneType' and 'NoneType'
