# działania z plikami
# filehandler

# fh = open("test.log", "w" )
# fh.write("Radek")
# fh.close()

# context manager
# with - context manager w pythonie

with open("test.log", "w", encoding="utf-8") as f:
    f.write("Powitanie\n")

# x
# FileExistsError: [Errno 17] File exists: 'test.log'
# with open("test.log", "x", encoding="utf-8") as f:
#     f.write("Powitanie\n")

with open("test.log", "w", encoding="utf-8") as f:
    f.write("Nowe dane\n")
    f.write("Nowe dane kolejne\n")

# a
with open("test.log", "a", encoding="utf-8") as f:
    f.write("Dodane\n")
    f.write("Dodane\n")
    f.write("Dodane\n")
    f.write("Dośdane\n")

with open("test.log", "r", encoding="utf-8") as f:
    lines = f.read()

print(lines)
#  Dodane
# Dodane
# Dodane
