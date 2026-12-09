# wyjatki - błedy wykonywania programu

# print(5 / 0)
# Traceback (most recent call last):
#   File "C:\Users\CSComarch\PycharmProjects\PythonProjectPodstawy_7_12_2026\day3\wyjatki.py", line 3, in <module>
#     print(5 / 0)
#           ~~^~~
# ZeroDivisionError: division by zero
#
# Process finished with exit code 1

try:
    # print(5 / 0)
    # int("W")
    # print("Ania" + 2)
    # raise KeyError("Bład klucza")
    wynik = 90 / 3
except ZeroDivisionError:
    print("Nie dziel przez zero")
except ValueError:
    print("Bład wartości")
except TypeError:
    print("Bład typu")
except Exception as e:
    print("Bład:", e)
else:  # tylko gdy nie ma błedu
    print(wynik)
finally:  # wykonana się zawsze
    print("kolejny wiersz")

print("Dalsza częśc programu")
# Nie dziel przez zero
# Dalsza częśc programu
#
# Process finished with exit code 0
# Bład: 'Bład klucza'
# Dalsza częśc programu

# 30.0
# Dalsza częśc programu

# 30.0
# kolejny wiersz
# Dalsza częśc programu
