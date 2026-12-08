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
