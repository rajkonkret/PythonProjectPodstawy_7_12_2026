# kolekcje

# lista - zachowuje kolejność, pozwala przechowywac dowolną ilośc danych, różnego typu na raz

# pusta lista
lista = []
print(lista)  # []
print(type(lista))  # <class 'list'>

pusta_lista = list()
print(pusta_lista)  # []
print(type(pusta_lista))  # <class 'list'>

# dodawanie leemntów do listy
lista.append("Radek")
lista.append("Radek")
lista.append("Tomek")
lista.append("Zenek")
lista.append("Klaudia")
lista.append("Kasia")
lista.append("Marek")
print(lista)
# ['Radek', 'Radek', 'Tomek', 'Zenek', 'Klaudia', 'Kasia', 'Marek']

# długośc listy
print(len(lista))  # 7 elementów

# ['Radek', 'Radek', 'Tomek', 'Zenek', 'Klaudia', 'Kasia', 'Marek']
#     0         1       2        3         4         5        6

print(lista[2])  # Tomek
print(lista[5])  # Kasia

# print(lista[10])  # IndexError: list index out of range

# ostatni eleemnt listy
print(lista[6])  # Marek
print(lista[len(lista) - 1])  # Marek
print(lista[-1])  # Marek

print(lista[-2])  # Kasia

# ['Radek', 'Radek', 'Tomek', 'Zenek', 'Klaudia', 'Kasia', 'Marek']
#     0         1       2        3         4         5        6
#    -7         -6      -5       -4       -3         -2       -1

# naukapythona.pl

# slicowanie - fragment listy
print(lista[0:3])  # ['Radek', 'Radek', 'Tomek']
print(lista[:3])  # ['Radek', 'Radek', 'Tomek']

print(lista[2:])  # ['Tomek', 'Zenek', 'Klaudia', 'Kasia', 'Marek'], z ostatnim włacznie
print(lista[2:6])  # ['Tomek', 'Zenek', 'Klaudia', 'Kasia'], bez ostatniego

print(lista[2:10])  # ['Tomek', 'Zenek', 'Klaudia', 'Kasia', 'Marek']

print(lista[15:20])  # [] - pusta lista

print(lista[:])  # ['Radek', 'Radek', 'Tomek', 'Zenek', 'Klaudia', 'Kasia', 'Marek']

# ['Radek', 'Radek', 'Tomek', 'Zenek', 'Klaudia', 'Kasia', 'Marek']
#     0         1       2        3         4         5        6
#    -7         -6      -5       -4       -3         -2       -1

print(lista[-2:0])  # [5:0] -> []
print(lista[0:-2])  # [0:5] -> ['Radek', 'Radek', 'Tomek', 'Zenek', 'Klaudia']

# wygenerowac listę z zakresu od 0 do 14
# lista_15 = [0, 1, 2...]
# range()
lista_15 = list(range(15))  # od 0 do 14
print(lista_15)
# [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]

print(lista_15[::2])  # [0, 2, 4, 6, 8, 10, 12, 14]
print(lista_15[::3])  # [0, 3, 6, 9, 12] [start:stop:krok]

print(lista[::-1])  # odwrotna kolejność
# ['Marek', 'Kasia', 'Klaudia', 'Zenek', 'Tomek', 'Radek', 'Radek']

print(list(range(5, 15, 2)))  # (start, stop, krok) [5, 7, 9, 11, 13]

lista1 = [1, 2, 3]
lista2 = [4, 5, 6]
print(lista1 + lista2)  # [1, 2, 3, 4, 5, 6]

lista1.append(list(range(5, 9)))
print(lista1)  # [1, 2, 3, [5, 6, 7, 8]] - lista w liście

lista2.extend(list(range(5, 9)))
print(lista2)  # [4, 5, 6, 5, 6, 7, 8] - jako kolejne elemnty listy

# python nie ma danych typu tablica (array)
tablica = [[1, 2], [3, 4]]
print(tablica)  # [[1, 2], [3, 4]]
# numpy - tablice/macierze

print(lista)
# ['Radek', 'Radek', 'Tomek', 'Zenek', 'Klaudia', 'Kasia', 'Marek']

# nadpisanie na wskazanym indeksie
lista[1] = "Ania"
print(lista)
# ['Radek', 'Ania', 'Tomek', 'Zenek', 'Klaudia', 'Kasia', 'Marek']

# dopisanie elementu we wskazanym miejscu (indeksie)
lista.insert(1, "Ola")
print(lista)
# ['Radek', 'Ola', 'Ania', 'Tomek', 'Zenek', 'Klaudia', 'Kasia', 'Marek']

# sprawdzenie indexu
print(lista.index("Zenek"))  # 4

# dopisac do listy eleemnt, który juz jest
# sprawdzic indexx tego elementu
lista.append("Tomek")
print(lista)
print(lista.index("Tomek"))
# ['Radek', 'Ola', 'Ania', 'Tomek', 'Zenek', 'Klaudia', 'Kasia', 'Marek', 'Tomek']
# indeks numer 3

# usuniecie elementu z listy, pierwszy z lewej
lista.remove("Tomek")
print(lista)
# ['Radek', 'Ola', 'Ania', 'Zenek', 'Klaudia', 'Kasia', 'Marek', 'Tomek']

# usunięcie po indeksie, zwraca usunięty element
print(lista.pop(2))  # Ania
print(lista)
# ['Radek', 'Ola', 'Zenek', 'Klaudia', 'Kasia', 'Marek', 'Tomek']

zmienna = lista.pop()  # usunie ostatni element
print(zmienna)  # Tomek

# typy proste
a = 1
b = 3
a = b
print(f'{a=}, {b=}')  # a=3, b=3

b = 9
print(f'{a=}, {b=}')  # a=3, b=9

# kolekcja
lista2 = lista  # kopia adresu, referencji
print(lista2)
print(lista)
# ['Radek', 'Ola', 'Zenek', 'Klaudia', 'Kasia', 'Marek']
# ['Radek', 'Ola', 'Zenek', 'Klaudia', 'Kasia', 'Marek']

lista_copy = lista.copy()  # kopia listy w nowym miejscu

lista.clear()  # kasowanie elementów listy
print(lista2)  # []
print(lista)  # []
print(lista_copy)  # ['Radek', 'Ola', 'Zenek', 'Klaudia', 'Kasia', 'Marek']

# id()
print(id(lista))  # 1787770952320
print(id(lista2))  # 1787770952320
print(id(lista_copy))  # 1787772878656

liczby = [54, 999, 12.34, 34, 567, 999]
print(type(liczby))  # <class 'list'>

# wypisac liczby
# nadpisac czwarty element
# wyciagnąc elementy od pierwszego do trzeciego włacznie
# wypisac po indeksie ujemnym i dodatnim

print(liczby)
liczby[3] = 666
print(liczby[0:3])  # [54, 999, 12.34]
print(liczby[:3])  # [54, 999, 12.34]
print(liczby[2])  # 12.34
print(liczby[-2])  # 567
print(liczby[-2:])  # [567, 999]

liczby = [54, 999, 12.34, 34, 567, 999]
liczby.sort()  # zmienia oryginał
print(liczby)  # [12.34, 34, 54, 567, 999, 999]

liczby.append("A")
print(liczby)  # [12.34, 34, 54, 567, 999, 999, 'A']

# liczby.sort()  # TypeError: '<' not supported between instances of 'str' and 'int'

print(ord("a"))  # kod ascii, 97
# print(ord("AB"))  # TypeError: ord() expected a character, but string of length 2 found
print(chr(97))  # "a"

print(lista_copy)  # ['Radek', 'Ola', 'Zenek', 'Klaudia', 'Kasia', 'Marek']
lista_copy.sort()
print(lista_copy)  # ['Kasia', 'Klaudia', 'Marek', 'Ola', 'Radek', 'Zenek']

lista_copy.append('Karolina')
print(lista_copy)
# ['Kasia', 'Klaudia', 'Marek', 'Ola', 'Radek', 'Zenek', 'Karolina']

lista_copy.sort(reverse=True)
print(lista_copy)
# ['Zenek', 'Radek', 'Ola', 'Marek', 'Klaudia', 'Kasia', 'Karolina']

tekst = "Pyth on ."

# list(), []

lista1 = [tekst]
print(lista1)  # ['Pyth on .']

#  rozpakowanie sekwencji
lista_tekst = list(tekst)
print(lista_tekst)
# ['P', 'y', 't', 'h', ' ', 'o', 'n', ' ', '.']

krotka = tuple(lista_copy)
print(krotka)
# ('Zenek', 'Radek', 'Ola', 'Marek', 'Klaudia', 'Kasia', 'Karolina')
