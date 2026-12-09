# działania z plikami
# filehandler

# fh = open("test.log", "w" )
# fh.write("Radek")
# fh.close()

# context manager
# with - context manager w pythonie

with open("test.log", "w") as f:
    f.write("Powitanie\n")

# x
# FileExistsError: [Errno 17] File exists: 'test.log'
# with open("test.log", "x") as f:
#     f.write("Powitanie\n")

with open("test.log", "w") as f:
    f.write("Nowe dane\n")
    f.write("Nowe dane kolejne\n")

# a
with open("test.log", "a") as f:
    f.write("Dodane\n")
    f.write("Dodane\n")
    f.write("Dodane\n")

with open("test.log", "r") as f:
    lines = f.read()

print(lines)
#  Dodane
# Dodane
# Dodane
