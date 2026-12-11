# klasa abstrakcyjna
from abc import ABC, abstractmethod


# klasa abstrakcyjna - nie mozna tworzyc obiektów tej klasy
class Ptak(ABC):
    """
    Klasa Ptak opisująca ptaka w Pythonie
    """

    def __init__(self, gatunek, szybkosc):
        """
        Metoda inicjalizująca
        :param gatunek:
        :param szybkosc:
        """
        self.gatunek = gatunek
        self.szybkosc = szybkosc

    def latam(self):
        print("Tu", self.gatunek, "Lecę z szybkością:", self.szybkosc, "km/h")

    @abstractmethod  # metoda abstrakcyjna
    def wydaj_odglos(self):
        pass

    def __str__(self) -> str:
        return f"{self.gatunek} {self.szybkosc}"


# dziedziczenie
class Kura(Ptak):
    """
    Klasa Kura dziedziczy po klasie Ptak
    """

    def __init__(self, gatunek):
        super().__init__(gatunek, 0)  # musimy wywołac z klasy nadrzędnej super()

    def latam(self):
        print("Tu", self.gatunek, "Ja nie latam")

    def wydaj_odglos(self):
        print("Ko ko ko koko ")


# dodanie klasy Orzel
#


# TypeError: Can't instantiate abstract class Ptak without an implementation
# for abstract method 'wydaj_odglos'
# or1 = Ptak("Orzeł", 50)
# or1.latam()
# # Tu Orzeł Lecę z szybkością: 50 km/h
# print(or1)  # Orzeł 50
# kur1 = Ptak("Kura", 0)
# kur1.latam()  # Tu Kura Lecę z szybkością: 0 km/h

kur2 = Kura("Kura zielononóżka")
kur2.latam()
# Tu Kura zielononóżka Ja nie latam
kur2.wydaj_odglos()