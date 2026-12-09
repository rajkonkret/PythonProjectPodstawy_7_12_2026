# napisać aplikację  kalkulator
# while True
# menu z opcjami
# wyświetlić ładnie wynik -> f-string -> 5 * 8 = 40
# obsłużyc wyjątki

while True:
    print("""
    1. Dodawanie
    2. Odejmowanie
    5. Koniec
    """)

    odp = input("Wybierz opcję z menu: ")

    if odp not in ['1', '2', '3', '4']:
        break

    try:
        a = float(input("Podaj pierwszą liczbę: "))
        b = float(input("Podaj drugą liczbę: "))

        if odp == "1":
            print(f"Dodawanie: {a} + {b} = {a + b}")
        elif odp == "2":
            print(f"Odejmowanie: {a} - {b} = {a - b}")


    except ZeroDivisionError:
        print("Nie dziel przez zero")
    except Exception as e:
        print("Błąd:", e)
    finally:
        print("Obliczenia wykonane")

# Podaj drugą liczbę: 3
# Dodawanie: 2.0 + 3.0 = 5.0
# Obliczenia wykonane

dane = input("Podaj wyrażenie:")
print(eval(dane))
# Podaj wyrażenie:>? 5 +6
# 11
