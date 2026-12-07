user = 'Tomek'  # str
wiek = 51  # int
liczba = 987098789543123456  # int

wersja = 3.90001
print(type(wersja))  # <class 'float'>, zmiennoprzecinkowe

print("Witaj %s, masz teraz %d lat." % (user, wiek))
# Witaj Tomek, masz teraz 51 lat.
# %d - digit
# %s - str

# print("Witaj %d, masz teraz %s lat." % (user, wiek))
# TypeError: format argument 1: %d requires a real number, not str


# %i - int, %f - float
print("Używamy wersji Pythona %i" % 3)  # Używamy wersji Pythona 3
print("Używamy wersji Pythona %f" % 3)  # Używamy wersji Pythona 3.000000
print("Używamy wersji Pythona %.2f" % 3)  # Używamy wersji Pythona 3.00
print("Używamy wersji Pythona %.1f" % 3)  # Używamy wersji Pythona 3.0
print("Używamy wersji Pythona %.1f" % 3.9)  # Używamy wersji Pythona 3.0
print("Używamy wersji Pythona %.0f" % 3.9)  # Używamy wersji Pythona 4
print("Używamy wersji Pythona %.f" % 3.9)  # Używamy wersji Pythona 4

x = 3.8769
print(f"%.2f" % x)  # 3.88
print(x)  # 3.8769

print(f"Używamy wersji Pythona {wersja}")  # Używamy wersji Pythona 3.90001
print(f"Używamy wersji Pythona {wersja:.2f}")  # Używamy wersji Pythona 3.90
print(f"Używamy wersji Pythona {wersja:.1f}")  # Używamy wersji Pythona 3.9
print(f"Używamy wersji Pythona {wersja:.0f}")  # Używamy wersji Pythona 4
# print(f"Używamy wersji Pythona {wersja:.f}") # ValueError: Format specifier missing precision

print(f"{user:<10}")  # "Tomek     "
print(f"{user:>15}")  # "          Tomek"
print(f"{user:^15}")  # "     Tomek     "
print(f"{user:.^15}")  # ".....Tomek....."

print(liczba)  # 987098789543123456
print(f"Nasza duża liczba: {liczba:,}")  # Nasza duża liczba: 987,098,789,543,123,456
print(f"Nasza duża liczba: {liczba:_}")  # Nasza duża liczba: 987_098_789_543_123_456
print(f"Nasza duża liczba: {liczba:_}".replace("_", " "))  # Nasza duża liczba: 987 098 789 543 123 456
print(f"Nasza duża liczba: {liczba:_}".replace("_", "."))  # Nasza duża liczba: 987.098.789.543.123.456

# liczba = 1500000000
liczba = 1_500_000_000
print(type(liczba))  # <class 'int'>
print(liczba)  # 1500000000
