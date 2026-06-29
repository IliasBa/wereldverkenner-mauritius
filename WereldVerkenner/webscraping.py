import requests
from bs4 import BeautifulSoup
import re
print("start")

maanden = {
    "january": "januari", "february": "februari", "march": "maart",
    "april": "april", "may": "mei", "june": "juni",
    "july": "juli", "august": "augustus", "september": "september",
    "october": "oktober", "november": "november", "december": "december"
}

def convert_rupees(inr_price):
    rate = 83
    return inr_price / rate

def things_to_do():
    url = "https://www.holidify.com/places/mauritius/sightseeing-and-things-to-do.html"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser") # html.parser is belangrijk: zonder dit krijg je extra waarschuwingen(werkt wel nog steeds zonder)
    cards = soup.find_all("div", class_="col-12 col-md-6 pr-md-3")
    activiteiten = []
    for card in cards:
        titel = card.find("h3")
        locatie = None
        p_tags = card.find_all("p", class_="mb-2")
        prijs = card.find("span", class_="price")

        if prijs:
            prijs = prijs.text.strip()
        else:
            prijs = "0"

        prijs = prijs.replace("₹", "").replace(",", "")
        prijs = int(prijs)
        prijs = round(convert_rupees(prijs))

        for p in p_tags:
            if "Located in" in p.text:
                locatie = p.text.replace("Located in :", "").strip()
                break

        if locatie:
            activiteiten.append({
                "naam": titel.text.strip(),
                "locatie": locatie,
                "prijs": prijs
            })
        else:
            activiteiten.append({
                "naam": titel.text.strip(),
                "locatie": "Mauritius (overral)",
                "prijs": prijs
            })
    
    return activiteiten[:30]

# nu heb ik activiteiten maar deze moeten herkend worden op basis van de interesse van de profiel
# bv: profiel interesse= gastronomie -> lijst met sleutelwoorden die hiermee te maken hebben("food", "market", "restaurant", ...)
print(things_to_do())


def budget():
    url = "https://worldrouteguide.com/destinations/port-louis"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    tiers = soup.find_all("div", class_="tier")

    data = {}

    for tier in tiers:
        label = tier.find("span", class_="tier-label")
        price = tier.find("span", class_="tier-price")

        if label and price:
            key = label.text.strip().lower()
            value = price.text.strip()
            value = value.replace("$","").replace("/day","")
            prijzen = value.split("-")

            if len(prijzen) == 1:
                value = [int(prijzen[0].replace("+", "")), 9900]
            else:
                value = [int(prijzen[0]), int(prijzen[1])]


            data[key] = value

    return data

print(budget())

def get_info():
    url = "https://www.numbeo.com/cost-of-living/in/Port-Louis"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    rijen = soup.find_all("tr")
    
    for rij in rijen:
        tekst = rij.get_text()
        prijs = rij.find("span", class_="first_currency")

        if prijs:
            prijs_tekst = prijs.text.replace("Rs", "").replace(",", "").strip()
            prijs_getal = float(prijs_tekst)

            if "1 Bedroom Apartment Outside" in tekst:
                slaapprijs = convert_rupees(prijs_getal)
                slaapprijs = slaapprijs / 30

            if "Taxi 1 km" in tekst:
                taxiprijs = convert_rupees(prijs_getal)

    return {
    "slaapprijs_per_nacht": round(slaapprijs, 2),
    "taxiprijs_per_km": round(taxiprijs, 2)
    }
    # returnen als dictionary zodat ik het naar data.py kan zetten om in een json bestand op te slaan

print(get_info())


def get_evenementen():
    url = "https://mauritiusattractions.com/national-holidays-and-festivals-i-39.html"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    
    titels = soup.find_all("h3", class_="title_variation_2")
    
    resultaat = {}
    
    for titel in titels:
        tekst = titel.text.strip()
        match = re.search(r'\(([^)]+)\)\s*$', tekst)
        if match:
            maand_deel = match.group(1).lower()
            titel_deel = tekst[:match.start()].strip().rstrip("–").rstrip("-").strip()

            for engels, nederlands in maanden.items():
                if engels in maand_deel:
                    if nederlands not in resultaat:
                        resultaat[nederlands] = []
                    resultaat[nederlands].append(titel_deel)

    return resultaat

print(get_evenementen())