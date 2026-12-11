class Ptak:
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

    def __str__(self) -> str:
        return f"{self.gatunek} {self.szybkosc}"


or1 = Ptak("Orzeł", 50)
or1.latam()
# Tu Orzeł Lecę z szybkością: 50 km/h
print(or1)  # Orzeł 50
kur1 = Ptak("Kura", 0)
kur1.latam()  # Tu Kura Lecę z szybkością: 0 km/h
