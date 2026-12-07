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
