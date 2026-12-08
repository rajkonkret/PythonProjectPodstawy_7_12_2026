# słownik - para {klucz : wartosc}
# {'user' : 'Radek'}
# {"firstName":"John", "lastName":"Doe"}
# słownik jest odpowiednikiem jsona
# klucze nie mogą się powtarzać

# pusty słownik
dictionary = {}
print(dictionary)  # {}
print(type(dictionary))  # <class 'dict'>

dict_1 = dict()
print(dict_1)  # {}
print(type(dict_1))  # <class 'dict'>

# dodanie elemntu do słownika
dictionary['imie'] = "Radek"
print(dictionary)  # {'imie': 'Radek'}

# dodac klucz wiek
dictionary['wiek'] = 54
print(dictionary)  # {'imie': 'Radek', 'wiek': 54}

# klucz, wartość, para
print(dictionary.keys())
print(dictionary.values())
print(dictionary.items())
# dict_keys(['imie', 'wiek'])
# dict_values(['Radek', 54])
# dict_items([('imie', 'Radek'), ('wiek', 54)])

# nadpisanie wartości
dictionary['imie'] = "Tomek"
print(dictionary)  # {'imie': 'Tomek', 'wiek': 54}

dictionary['imie'] = ["Radek", "Tomek", "Anna"]
print(dictionary)
# {'imie': ['Radek', 'Tomek', 'Anna'], 'wiek': 54}

# wypisac Tomek
print(dictionary['imie'])  # ['Radek', 'Tomek', 'Anna']
print(dictionary['imie'][1])  # Tomek

# print(dictionary['Imie'])  # KeyError: 'Imie'
print(dictionary['Imie'.lower()])  # ['Radek', 'Tomek', 'Anna']

print(dictionary.get("Imie"))  # None
print(dictionary.get("Imie", "default"))  # "default"

print(chr(223))  # ß
print("\u00DF")  # ß
print("\N{LATIN SMALL LETTER SHARP S}")  # ß

name1 = "GROSS"
name2 = "groß"

print(name1 == name2)  # False
print(name1.lower() == name2.lower())  # False
# Return a version of the string suitable for caseless comparisons.
print(name1.casefold() == name2.casefold())  # True

dictionary.update({'date': '12-12-2067'})
print(dictionary)
# {'imie': ['Radek', 'Tomek', 'Anna'], 'wiek': 54, 'date': '12-12-2067'}

# [('imie', 'Radek'), ('wiek', 54)]
dict_small = {'x': 20}
dict_small.update([('a', 4), ('z', 89)])
print(dict_small)  # {'x': 20, 'a': 4, 'z': 89}

# input() - wprowadzanie danych

# tekst = input("Podaj imię: ")
# print(tekst)
# # Podaj imię: Radek
# # Radek

# napisac aplikacje kalkulator
# a + b
# a = int(input("Podaj wartośc a:"))
# b = input("Podaj wartośc b:")
# print(int(a) + float(b))
# Podaj wartośc a:6
# Podaj wartośc b:9
# 15.0

# napisac program słownik pol-ang
pol_ang = {"pies": "dog", "kot": "cat", "dach": "roof"}
print("Znam takie słowa:", pol_ang.keys())
odp = input("Podaj słówko do przetłumaczenia: ")

print(f"""
Prawidłowa odpowiedź dla: {odp}
to: {pol_ang.get(odp.strip().casefold(), "Nie mam takiego słowa")}
""")
# Prawidłowa odpowiedź dla:  Pies
# to: dog
