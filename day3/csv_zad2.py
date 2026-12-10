import csv

# filename = "records.csv"
# filename = "records_discount.csv"
filename = "records_discount_semi.csv"

columns = []
rows = []

with open(filename, "r") as f:
    dialect = csv.Sniffer().sniff(f.read(1024))
    print(dialect.delimiter)  # ;
    print(dialect.quotechar)  # "

    # StopIteration
    f.seek(0)  # ustaw odczyt od początku

    # csv_reader = csv.reader(f, delimiter=";")
    csv_reader = csv.reader(f, delimiter=dialect.delimiter)
    print(csv_reader)

    # print(csv_reader.dialect.delimiter)

    # StopIteration - koniec danych
    columns = next(csv_reader)  # odczytaj wiersz i usyaw na następny

    for row in csv_reader:  # start od kolejnego wiersza, od drugiego
        rows.append(row)

print("Columns:", columns)  # Columns: ['name', 'branch', 'year', 'cgpa']
print("Rows:", rows)
# Rows: [['radek', 'coe', '3', '0']]
