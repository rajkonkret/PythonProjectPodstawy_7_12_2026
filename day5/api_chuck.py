# REST API (interfejs programistyczny oparty na architekturze Representational State Transfer)
# to popularny sposób komunikacji między aplikacjami przez protokół HTTP,
# w którym dane traktowane są jako zasoby pod konkretnymi adresami URL (najczęściej w formacie JSON).
#
# Jak to działa w praktyce?
#
# Klient (np. aplikacja webowa, mobilna czy inny serwis) wysyła żądanie HTTP na wskazany adres (np. /users/42),
# używając odpowiedniej metody oraz odbiera odpowiedź wraz z kodem statusu:
# • GET – pobiera zasób lub ich listę (np. pobranie danych użytkownika).
# • POST – tworzy nowy zasób (np. rejestracja nowego konta; często zwraca status 201 Created).
# • PUT / PATCH – aktualizuje istniejący zasób (PUT zwykle zastępuje całość, PATCH zmienia wybrane pola).
# • DELETE – usuwa wskazany zasób.
# CRUD - CREATE, READ, UPDATE, DELETE
# Działanie	        Instrukcja SQL	HTTP	            DDS
# Create	        INSERT	        PUT / POST	        write
# Read (Retrieve)	SELECT	        GET	                read / take
# Update        	UPDATE	        POST / PUT / PATCH	write
# Delete (Destroy)	DELETE	        DELETE	            dispose

# https://github.com/public-apis/public-apis

# klient http
# httpx, niquest
import requests
# pip install requests

url = "https://api.chucknorris.io/jokes/random"