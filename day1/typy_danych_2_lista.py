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
