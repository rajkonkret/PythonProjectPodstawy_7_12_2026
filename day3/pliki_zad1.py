# działania z plikami
# filehandler

# fh = open("test.log", "w" )
# fh.write("Radek")
# fh.close()

# context manager
# with - context manager w pythonie

with open("test.log", "w") as f:
    f.write("Powitanie\n")
