tekst = 'Witaj Świecie'
print(tekst)
print(type(tekst))

# Witaj Świecie
# <class 'str'>

# Return a copy of the string converted to uppercase.
tekst.upper()
print(tekst)  # Witaj Świecie

# teksty są niemutowalne
# wyświetlanie kopie
print(tekst.upper())  # WITAJ ŚWIECIE

tekst_upper = tekst.upper()
print(tekst_upper)  # WITAJ ŚWIECIE
print(tekst_upper)  # WITAJ ŚWIECIE
print(tekst_upper)  # WITAJ ŚWIECIE
print(tekst_upper)  # WITAJ ŚWIECIE

# lower, capitalize, title
print(tekst.lower())
print(tekst.capitalize())
print(tekst.title())
# witaj świecie
# Witaj świecie
# Witaj Świecie

print(tekst)  # Witaj Świecie

print(len(tekst))  # 13 len() - długosc sekwencji

# Witaj Świecie
# 0123456789... numerowanie od zera

print(tekst[0])  # W
print(tekst[1])  # i
print(tekst[7])  # w

print(tekst.index("a"))  # index numer: 3

# "e"
print(tekst.index("e"))  # index 9 - pierwszy z lewej
print(tekst.count("e"))  # występuje 2 razy

# "w"
print(tekst.lower().count("w"))  # występuje 2 razy

# Witaj Świecie
# 0123456789... numerowanie od zera

print(tekst.count("j", 0, 4))  # występuje 0 razy, z prawej strony zbiór otwarty -> 0123
print(tekst.count("a", 3, 4))  # wystapi raz 1
print(tekst.count("a", 3, 3))  # wystapi 0

print(tekst.removeprefix("Witaj"))  # " Świecie"
print(tekst.removesuffix("Świecie"))  # "Witaj "

# strip() - usunięcie białych znaków, wiodących i końćzących spacji
print(tekst.removesuffix("Świecie").strip())  # "Witaj"

encode_s = tekst.encode("utf-8")
print(encode_s)  # b'Witaj \xc5\x9awiecie'
print(type(encode_s))  # <class 'bytes'> typ bajtowy
# \xc5\x9a kod Ś w unicode
# \x znak w systemie szesnastkowy
print(encode_s.decode('utf-8'))  # Witaj Świecie

imie = "Radek"
print(len(imie))  # długosc 5

# Mam na imię ... .
print("Mam na imię " + str(imie) + ".")
# Mam na imię Radek.

print("Mam na imię", imie, ".")  # Mam na imię Radek .
print("Mam na imię", imie, "\b.")  # Mam na imię Radek.
# \b backspace

# f-string - wstrzyknięcie zawartosći zmiennej do tekstu
tekst_format = f"Mam na imię {imie}."
print(tekst_format)  # Mam na imię Radek.

tekst_format = f"\tMam na imię {imie}.\nLubię Pythona.\b"
# \t tab
# \n znak nowej linia
print(tekst_format)
# "	 Mam na imię Radek.
# Lubię Pythona"

print(f"""   Mam na imię {imie}
i lubie Pythona.""")
# "   Mam na imię Radek
# i lubie Pythona."

print('''tekst''')  # tekst

"""
komentarz
    wielolinijkowy - docstring"""

print(print.__doc__)
#   sep
#     string inserted between values, default a space.
#   end
#     string appended after the last value, default a newline.
#   file
#     a file-like object (stream); defaults to the current sys.stdout.
#   flush
#     whether to forcibly flush the stream.

print('Imie:', imie)  # Imie: Radek
print('Imie:', imie, sep="_ _")  # Imie:_ _Radek

print("Radek:", end="-")
print("Tomek")  # Radek:-Tomek
print("Nowa linia")  # Nowa linia

starszy = "Witaj %s!"  # %s - str
print(starszy % imie)  # Witaj Radek! %s -> imie

# zabraniam używać
print("Witaj {}!".format("Radek"))  # Witaj Radek!
