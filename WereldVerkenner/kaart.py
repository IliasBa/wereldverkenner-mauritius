import folium
from folium.plugins import HeatMap
import json
from klimaat import get_coordinaten
from config import API_KEY
from matching import sleutelwoorden

def get_categorie(activiteit_naam):
    naam = activiteit_naam.lower()
    for categorie, woorden in sleutelwoorden.items():
        for woord in woorden:
            if woord in naam:
                return categorie
    return "stedentrip"  # fallback

kleuren = {
    "zon en zee": "blue",
    "avontuur": "red",
    "cultuur en geschiedenis": "purple",
    "natuur en wildlife": "green",
    "stedentrip": "orange",
    "gastronomie": "pink",
    "wellness en spa": "lightblue",
    "backpacker en budget": "gray"
}

with open("activiteiten_uitgebreid.json", "r", encoding="utf-8") as f:
    activiteiten = json.load(f)



def attracties_kaart(profiel=None, regio=None):

    """
    Genereert een kaart die de locatie van de activiteiten weergeeft met extra info.
    
    Parameters:
        profiel (dict)
        regio (string)
    
    Returns:
        geen return
        genereert en slaat de kaart op als attracties_kaart.html
    """
    kaart = folium.Map(location=[-20.2, 57.5], zoom_start=10)

    heat_data = []
    categorie_teller = {}

    for activiteit in activiteiten:

        if regio and regio.lower() not in activiteit["locatie"].lower():
            continue

        # filter op profiel
        if profiel:
            categorie = get_categorie(activiteit["naam"])
            if categorie not in profiel["interesses"]:
                continue

        lat, lon = get_coordinaten(activiteit["locatie"], API_KEY)
    
        if lat is None:
            lat, lon = -20.2, 57.5
        heat_data.append([lat, lon, activiteit["beoordeling"]])

        popup_tekst = f"""
        <b>{activiteit["naam"]}</b><br>
        Beoordeling: {activiteit["beoordeling"]}/5<br>
        {activiteit["beschrijving"]}<br>
        """
        categorie = get_categorie(activiteit["naam"])
        categorie_teller[categorie] = categorie_teller.get(categorie, 0) + 1
        kleur = kleuren.get(categorie, "gray")

        folium.Marker(
            location=[lat, lon],
            popup=folium.Popup(popup_tekst, max_width=300),
            icon=folium.Icon(color=kleur)
        ).add_to(kaart)

    
    HeatMap(heat_data).add_to(kaart)

    if profiel:
        print("\nAantal attracties per categorie:")
        for cat, aantal in categorie_teller.items():
            print(f"  {cat}: {aantal}")

    kaart.save("attracties_kaart.html")

if __name__ == "__main__":
    profiel = {"interesses": ["zon en zee", "avontuur"]}
    attracties_kaart(profiel=profiel, regio="Chamarel")