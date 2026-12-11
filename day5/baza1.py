# baza danych - system przechowywania i przetwarzania danych, silnik
# bazy relacyjne, nierelacyjne
# sql, nosql
# Oracle, MSSql, mysql, postgres, terradata
# docker
# sqlite

import sqlite3

try:
    conn = sqlite3.connect('baza_danych.db')
    c = conn.cursor()
    print("Baza danych została podłaczona")
except sqlite3.Error as e:
    print("Błąd:", e)
finally:
    if conn:
        conn.close()
        print("Podłaczenie zostało zamknięte")
