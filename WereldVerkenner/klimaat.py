import json
import requests
import requests
import calendar
from config import API_KEY
import time

with open("activiteiten.json", "r", encoding="utf-8") as file:
    activiteiten = json.load(file)

def get_coordinaten(locatie, api_key):
    url = f"http://api.openweathermap.org/geo/1.0/direct?q={locatie},MU&limit=1&appid={api_key}"
    response = requests.get(url)
    data = response.json()
    if data:
        return data[0]["lat"], data[0]["lon"]
    return None, None



maanden = {
    "januari": "01", "februari": "02", "maart": "03",
    "april": "04", "mei": "05", "juni": "06",
    "juli": "07", "augustus": "08", "september": "09",
    "oktober": "10", "november": "11", "december": "12"
}

def get_klimaat_data(lat, lon, maand):

    jaar = 2024
    maand_nummer = int(maanden[maand.lower()])

    # laatste dag correct berekenen
    laatste_dag = calendar.monthrange(jaar, maand_nummer)[1]

    start_date = f"{jaar}-{maand_nummer:02d}-01"
    end_date = f"{jaar}-{maand_nummer:02d}-{laatste_dag}"

    url = (
        f"https://archive-api.open-meteo.com/v1/archive"
        f"?latitude={lat}&longitude={lon}"
        f"&start_date={start_date}&end_date={end_date}"
        f"&daily=temperature_2m_max,precipitation_sum"
        f"&timezone=auto"
    )

    try:
        response = requests.get(url, timeout=10)
        data = response.json()
    except Exception:
        return None, None

    temps = data["daily"]["temperature_2m_max"]
    rain = data["daily"]["precipitation_sum"]

    gemiddelde_temp = sum(temps) / len(temps)
    totale_regen = sum(rain)

    return gemiddelde_temp, totale_regen


def bereken_klimaat_score(gemiddelde_temp, totale_regen):

    if gemiddelde_temp is None or totale_regen is None:
        return 0

    if gemiddelde_temp < 20:
        temp_score = 0
    elif gemiddelde_temp > 32:
        temp_score = 50
    else:
        temp_score = (gemiddelde_temp - 20) / (32 - 20) * 50



    if totale_regen > 200:
        regen_score = 0
    elif totale_regen < 50:
        regen_score = 50
    else:
        regen_score = (200 - totale_regen) / (200 - 50) * 50

    # --- TOTAAL ---
    totaal = temp_score + regen_score

    return round(totaal, 2)


def klimaat_processing():
    locaties = []
    resultaat = {}
    for activiteit in activiteiten:
        locatie = activiteit["locatie"]

        if locatie != "Mauritius (overral)" and locatie not in locaties:
            locaties.append(locatie)

    for locatie in locaties:

        lat,lon = get_coordinaten(locatie, API_KEY)

        if lat is None:
            lat, lon = (-20.1609, 57.4989)

        for maand in maanden:
            temperatuur, neerslag = get_klimaat_data(lat, lon, maand)

            if temperatuur is None:
                label = "middelmatig"

            time.sleep(0.5)
            score = bereken_klimaat_score(temperatuur, neerslag)

            if score < 50:
                label = "slecht"
            elif 50 <= score < 65:
                label = "middelmatig"
            else:
                label = "goed"
            
            if locatie not in resultaat:
                resultaat[locatie] = {}

            resultaat[locatie][maand] = label

    return resultaat