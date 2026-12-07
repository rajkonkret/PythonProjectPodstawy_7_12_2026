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
