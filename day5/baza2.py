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

    query = """
    CREATE TABLE IF NOT EXISTS developers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    salary REAL NOT NULL);
            """

    c.execute(query)
    conn.commit()

    # insert = "INSERT INTO developers (id,name,salary) VALUES (1,'Radek',10000);"
    insert = "INSERT INTO developers (id,name,salary) VALUES (?,?,?);"

    # c.execute(insert)
    # c.execute(insert, (2,"Tomek", 5000))
    # c.executemany()
    # conn.commit()

    select = "SELECT * FROM developers;"
    for row in c.execute(select):
        print(row)
# Baza danych została podłaczona
# (1, 'Radek', 10000.0)
# (2, 'Tomek', 5000.0)
# Podłaczenie zostało zamknięte

    update = """
    UPDATE developers SET salary=11000 where id=1;
             """

    c.execute(update)
    conn.commit()

    delete= """
    DELETE FROM developers WHERE id=2;
            """

    c.execute(delete)
    conn.commit()
    # Baza danych została podłaczona
    # (1, 'Radek', 11000.0)
    # Podłaczenie zostało zamknięte
except sqlite3.Error as e:
    print("Błąd:", e)
finally:
    if conn:
        conn.close()
        print("Podłaczenie zostało zamknięte")
