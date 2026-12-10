# { "name":"John", "age":30, "city":"New York", "date":null}
#  json - dane typu klucz - wartość
# zawsze podwójne cudzysłowia
# None  -> null
# True -> true
# odpowiednikiem jsona jest słownik

#  orjson
import json

person_dict = {'name': 'Radek', 'age': 40, 'czy_pali': None}
print(type(person_dict))  # <class 'dict'>
print(person_dict)  # {'name': 'Radek', 'age': 40, 'czy_pali': None}

# zapis danych do pliku jako json
with open('nasze_dane.json', "w") as f:
    json.dump(person_dict, f)
# {"name": "Radek", "age": 40, "czy_pali": null}

# beautify
with open('nasze_dane_b.json', "w") as f:
    json.dump(person_dict, f, indent=4)

# {
#     "name": "Radek",
#     "age": 40,
#     "czy_pali": null
# }

# beautify, sorted
with open('nasze_dane_s.json', "w") as f:
    json.dump(person_dict, f, indent=4, sort_keys=True)
# {
#     "age": 40,
#     "czy_pali": null,
#     "name": "Radek"
# }

# odczyt
with open("nasze_dane.json", "r") as f:
    data = json.load(f)

print(data)
# {'name': 'Radek', 'age': 40, 'czy_pali': None}
print(type(data))  # <class 'dict'>

print("Imie:", data['name'])  # Imie: Radek
