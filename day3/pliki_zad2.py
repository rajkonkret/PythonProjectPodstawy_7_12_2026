with open("test.log", "r") as f:
    lines = f.read()

print(lines)

# charset-normalizer
import chardet

# pip install chardet

# odczyt binarny - rb
with open('test.log', "rb") as fh:
    raw_data = fh.read()

print(raw_data)
# b'Nowe dane\r\nNowe dane kolejne\r\nDodane\r\nDodane\r\nDodane\r\nDo\xc5\x9bdane\r\n'

result = chardet.detect(raw_data)
print(result)
# {'encoding': 'utf-8', 'confidence': 0.8356250000000001, 'language': 'pl', 'mime_type': 'text/plain'}
encoding = result['encoding']
print("Kodowanie znaków:", encoding)  # Kodowanie znaków: utf-8

print(50 * "-")
print(raw_data.decode(encoding=encoding))
# --------------------------------------------------
# Nowe dane
# Nowe dane kolejne
# Dodane
# Dodane
# Dodane
# Dośdane
