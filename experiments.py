import requests

currency_url = "https://cbu.uz/ru/arkhiv-kursov-valyut/json/"
response = requests.get(currency_url)

data = response.json()

for r in data:
    print(r)