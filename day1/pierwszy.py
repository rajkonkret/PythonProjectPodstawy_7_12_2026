# https://peps.python.org/pep-0008/
# lower_case_with_underscores

print()  # wypisz/wydrukuj
# Process finished with exit code 0 - program wykonał się bez błędu

print("Witaj Świecie")
print('Witaj Świecie')
# Witaj Świecie
# Witaj Świecie

# ctrl /
# print('Radek")
#   File "C:\Users\CSComarch\PycharmProjects\PythonProjectPodstawy_7_12_2026\day1\pierwszy.py", line 12
#     print('Radek")
#           ^
# SyntaxError: unterminated string literal (detected at line 12)
#
# Process finished with exit code 1

print("Radek")
print("Radek")
print("Radek")
print("Radek")
print("Radek")
print("Radek")
print("Radek")
# ctrl d - powielanie linii

# type() - sprawdzenie typu danych
print(type("Radek"))  # <class 'str'>, string, tekstowy

# ctrl alt l - formatowanie
print("29" + "89")  # 2989, konkatenacja, łaczennie tekstów

print(29 + 90)  # 119
print("Radek" + "1")  # Radek1

print(type(90))  # <class 'int'>

# sys
import sys

print(sys.int_info)
# sys.int_info(bits_per_digit=30, sizeof_digit=4,
# default_max_str_digits=4300, str_digits_check_threshold=640)

# print("29" + 80) # TypeError: can only concatenate str (not "int") to str

# rzutowanie typów
print(int("39") + int(30))  # 69
print("Radek" + str(1))  # Radek1

print(168 * "35")  # 353535353535353535353535353535353535353535353535353535353535353535353535...
print(168 * 35)  # 5880

print(int(168) * int("35"))  # 5880

# zmienna - pudełko na dane, szuflada

name = "Radek"
print(name)  # wypisanie zawartosci zmiennej, Radek
print(type(name))  # <class 'str'>

age = 89
print(age)  # 89
print(type(age))  # <class 'int'>

# typowanie dynamiczne
age = 'Radek'
print(age)  # Radek
print(type(age))  # <class 'str'>

print(age * 2)  # RadekRadek

# podpowiedzi typów (hinty)
name: str = "Radek"
print(name)
print(type(name))  # <class 'str'>

name = 90
print(name)  # 90

# mypy, pyright, ruff
# pip - menadzer pakietów
# pip install mypy
# (.venv) PS C:\Users\CSComarch\PycharmProjects\PythonProjectPodstawy_7_12_2026> mypy .\day1\pierwszy.py
# day1\pierwszy.py:70: error: Incompatible types in assignment (expression has type "str", variable has type "int")  [assignment]
# day1\pierwszy.py:77: error: Name "name" already defined on line 61  [no-redef]
# day1\pierwszy.py:81: error: Incompatible types in assignment (expression has type "int", variable has type "str")  [assignment]
# Found 3 errors in 1 file (checked 1 source file)
# (.venv) PS C:\Users\CSComarch\PycharmProjects\PythonProjectPodstawy_7_12_2026>
