# napisac funkcję obliczającą średnią ocen
# ma działać z dowolną liczbą argumentów
# ma obsłużyć błędy
# dodać imię ucznia
# statistics funkcje statystyczne: średnia, mediana...
import statistics


def srednia(name=None, *cyfry):  # dowolna ilośc arg pozycyjnych
    print(cyfry)

    count = len(cyfry)
    suma = sum(cyfry)

    suma_petla = 0
    # tab, shift tab
    try:
        for c in cyfry:
            suma_petla += c

        avg_petla = suma_petla / count
        avg = suma / count
    except Exception as e:
        print("Błąd:", e)
    else:
        print(f"Średnnia ucznia {name} wynosi: {avg_petla}")
        print(f"Średnnia  ucznia {name} wynosi: {avg}")
        print(f"Średnnia  ucznia {name} wynosi: {statistics.mean(cyfry)}")
    finally:
        print("Następny uczeń")


srednia()
srednia("Radek", 1, 2)
srednia("MAxciek", 1, 2, 3)
