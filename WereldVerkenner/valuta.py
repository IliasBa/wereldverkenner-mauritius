import requests
from config import CURRENCY_API_KEY

def get_wisselkoersen():
    url = f"https://v6.exchangerate-api.com/v6/405dfd7c06b689a8f351af44/latest/EUR"
    response = requests.get(url)
    data = response.json()
    
    koersen = data["conversion_rates"]
    mur_naar_usd = 1 / koersen["MUR"]
    
    return {
        "EUR": round(mur_naar_usd * koersen["EUR"], 6),
        "USD": round(mur_naar_usd, 6),
        "GBP": round(mur_naar_usd * koersen["GBP"], 6),
    }

print(get_wisselkoersen())

def converteer_prijs(prijs_mur, valuta="EUR"):
    koersen = get_wisselkoersen()
    if valuta not in koersen:
        print(f"Valuta {valuta} niet beschikbaar")
        return None
    return round(prijs_mur * koersen[valuta], 2)