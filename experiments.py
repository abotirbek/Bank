import requests
currency_url = "https://cbu.uz/ru/arkhiv-kursov-valyut/json/"
response = requests.get(currency_url)
data = response.json()
for d in data:
    print(f"{d['CcyNm_EN']} ({d['Ccy']}) --- {d['Rate']} UZS")