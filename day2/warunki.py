# instrukcje warunkowe
# instrukcje sterowania przpływem programu

# if
# w zależności od warunku wykona jeden lub drugi blok program
# wyrażenie warunkowe musi zwrócic bool (True lub False)

odp = True

if odp: print("Test")
# Test

if odp:
    # blok programu gdy warunek spełniony
    print("Test")
# Test

# debugger - narzędzie do wykonywania kodu krok po kroku
# pułapka - miejsce zatrzymania programu
# odp = False
if odp:
    print("Brawo")
    print("Brawo")
    print("Brawo")
    print("Brawo")
    print("Brawo")
    print("Brawo")

print('Dalsza cześć programu')
# Brawo
# Brawo
# Brawo
# Brawo
# Brawo
# Brawo
# Dalsza cześć programu
