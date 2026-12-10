a = 10
b = 10


def dodaj():
    a = 7  # lokalne zmienne
    b = 8
    print(a + b)


def dodaj2():
    print(a + b)


def dodaj3():
    global a
    a = 7  # uzywamy globalnej zmiennej
    b = 90
    print(a + b)
    c = a + b


print(f"Wartość a z góry {a}")  # Wartość a z góry 10
dodaj()  # 15
print(f"Wartość a z góry {a}")  # Wartość a z góry 10
dodaj2()  # 20
print(f"Wartość a z góry {a}")  # Wartość a z góry 10
dodaj3()  # 97
print(f"Wartość a z góry {a}")  # Wartość a z góry 7
print(a, b)  # 7 10
dodaj2()  # 17
# print(c)  # NameError: name 'c' is not defined
