class Human:
    """
    Klasa Human opisująca człowieka w Pythonie
    """

    def __init__(self, imie, wiek, wzrost, plec="k"):
        """
        Metoda inicjalizująca (konstruktor)
        :param imie:
        :param wiek:
        :param wzrost:
        :param plec:
        """
        self.imie = imie
        self.wiek = wiek
        self.wzrost = wzrost
        self.plec = plec

    def powitanie(self):
        print(f"Nazywam się: {self.imie}")
        # self - obiekt

    def ruszaj(self):

        if self.plec == "m":
            print("Ruszyłem w drogę")
        else:
            print("Ruszyłam w drogę")

    # dopisac metody wypisz_wiek(), wypisz_wzrost()
    def wypisz_wiek(self):
        print(f"Mam {self.wiek} lat.")

    def wypisz_wzrost(self):
        print(f"Mam {self.wzrost} cm wzrostu.")

    # __str__
    def __str__(self) -> str:
        return f"{self.imie} {self.wiek} {self.plec} {self.wzrost}"


# TypeError: Human.__init__() missing 3 required positional arguments: 'imie', 'wiek', and 'wzrost'
# cz1 = Human()
cz1 = Human("Radek", 67, 189, "m")
print(cz1)
# __str__ -> Radek 67 m 189
print(cz1.imie)
print(cz1.wiek)
print(cz1.wzrost)
print(cz1.plec)
cz1.powitanie()
# Radek
# 67
# 189
# m
# Nazywam się: Radek

cz2 = Human("Anna", 34, 167)
print(cz2)  # Anna 34 k 167
cz2.powitanie()
cz2.wypisz_wiek()
cz2.wypisz_wzrost()
cz2.ruszaj()
# Nazywam się: Anna
# Mam 34 lat.
# Mam 167 cm wzrostu.
# Ruszyłam w drogę
