# klient http
# httpx, niquest
import requests

# pip install requests

url = "https://api.nbp.pl/api/exchangerates/rates/a/eur/"

response = requests.get(url)
print(response)  # <Response [200]>
# 200 ok
# 3xx warningi, przekierowania
# 4xx 404 brak strony, 400 Bad Request
# 5xx błedy po stronie serwera  500 Internal Server Error
# https://pl.wikipedia.org/wiki/Kod_odpowiedzi_HTTP

print(response.text)

# nazwe waluty, kod waluty, kurs
data = response.json()
print(data)
print(type(data))  # <class 'dict'>
# {'table': 'A',
# 'currency': 'euro',
# 'code': 'EUR',
# 'rates': [{'no': '241/A/NBP/2026', 'effectiveDate': '2026-12-11', 'mid': 4.4788}]}

print(data.keys())
# dict_keys(['table', 'currency', 'code', 'rates'])

print("Waluta:", data['currency'])
print("Kod:", data['code'])
# Waluta: euro
# Kod: EUR

print("Kurs:", data['rates'])
# Kurs: [
# {'no': '241/A/NBP/2026', 'effectiveDate': '2026-12-11', 'mid': 4.4788}
# ]
print("Kurs:", data['rates'][0])
# Kurs: {'no': '241/A/NBP/2026', 'effectiveDate': '2026-12-11', 'mid': 4.4788}
print("Kurs:", data['rates'][0]['mid'])  # Kurs: 4.4788
# pydantic