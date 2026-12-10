# stworzyc funkcję kantor
# stworzyc dwie wew funkcje: eur, usd
# w zależności od parametru zrócic jedna z tych funkcji
# przekazenie kwoty do funkcji usd, eur

def kantor(waluta):
    print("Otwieram kantor")

    def usd(kwota):
        print(f"Wymieniam {kwota} eur na {kwota * 4.45} pln.")

    def eur(kwota):
        print(f"Wymieniam {kwota} usd na {kwota * 4.00} pln.")

    if waluta == "eur":
        return eur  # zwracamy adres funkcji, referencje
    else:
        return usd


kantor_eur = kantor("eur")
kantor_eur(1000)  # Wymieniam 1000 usd na 4000.0 pln.
kantor_eur(1000)  # Wymieniam 1000 usd na 4000.0 pln.
kantor_eur(1000)  # Wymieniam 1000 usd na 4000.0 pln.
kantor_eur(1000)  # Wymieniam 1000 usd na 4000.0 pln.

kantor_usd = kantor("usd")
kantor_eur(10000)
kantor_usd(10000)
# Wymieniam 10000 usd na 40000.0 pln.
# Wymieniam 10000 eur na 44500.0 pln.
