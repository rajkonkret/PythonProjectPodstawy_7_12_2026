# klasa - przepis, szablon
# cechy (zmienne)
# metody (funkcje)
# obiekt - instancja klasy
# klasa musi byc najpierw zadeklarowana
# tworzenie obiektu klasy uruchumia metodę inicjalizującą (konstruktor) __init__
# __del__ - destruktor
# paradygmaty -> hermetyzacja, dziedziczenie, polimorfizm, abstrakcja

# PascalCase, UpperCamelCase
class Human:
    # pass
    """Klasa Human opisująca człowieka w Pythonie"""

    imie = ""
    wiek = None
    plec = "k"

    def powitanie(self):
        print(f"Nazywam się: {self.imie}")
        # self - obiekt

    def ruszaj(self):

        if self.plec == "m":
            print("Ruszyłem w drogę")
        else:
            print("Ruszyłąm w drogę")

    def __str__(self) -> str:
        return f"{self.imie} {self.wiek} {self.plec}"


print(Human.__doc__)
# Klasa Human opisująca człowieka w Pythonie
#  pydoc -b - serwer dokumentacji
#  pydoc -w kl1 - plik html
# cd day4 - przejscie do katalogu day4
# cd .. - wyjscie do wyżsego katalogu

cz1 = Human()
print(cz1)  # <__main__.Human object at 0x0000023614DDFA10>

print(cz1.imie)
print(cz1.wiek)
print(cz1.plec)

cz1.imie = "Radek"
cz1.wiek = 67
cz1.plec = "m"

print(cz1.imie)
print(cz1.wiek)
print(cz1.plec)
# Radek
# 67
# m
cz1.powitanie()
# Nazywam się: Radek

cz2 = Human()
print(cz2)  # <__main__.Human object at 0x0000023614DDFA10>

print(cz2.imie)
print(cz2.wiek)
print(cz2.plec)

cz2.imie = "Anna"
cz2.wiek = 33

print(cz2.imie)
print(cz2.wiek)
print(cz2.plec)
cz2.powitanie()
# Anna
# 33
# k
# Nazywam się: Anna

cz1.ruszaj()
cz2.ruszaj()
# Ruszyłem w drogę
# Ruszyłąm w drogę

# po dopisaniu __str__
print(cz2)
# Anna 33 k
