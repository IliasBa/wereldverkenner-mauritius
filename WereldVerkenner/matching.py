import pandas as pd
from profiel import reiziger_profiel
import json
from config import API_KEY
from llm import genereer_motivatie
from visualisatie import staafdiagram
from valuta import converteer_prijs


with open("klimaat.json", "r", encoding="utf-8") as f:
    klimaat_data = json.load(f)

with open("info.json", "r", encoding="utf-8") as f:
    info = json.load(f)


sleutelwoorden = {
    "zon en zee": ["beach", "sea", "swim", "snorkel", "surf", "water", "dive", "catamaran", "dolphin", "whale", "sailing", "underwater", "coral", "parasail", "kitesurf", "windsurf", "solar sea"],
    "avontuur": ["hike", "trek", "climb", "rafting", "mountain", "quad", "explore", "helicopter", "adventure", "gorges", "waterfall", "crater", "zip"],
    "cultuur en geschiedenis": ["museum", "temple", "heritage", "historic", "unesco", "ghat", "chinatown", "colonial", "garden", "botanical"],
    "natuur en wildlife": ["nature", "park", "waterfall", "wildlife", "turtle", "earth", "coloured", "vanille", "casela", "ganga"],
    "stedentrip": ["city", "market", "shopping", "nightlife", "waterfront", "caudan", "port louis", "street"],
    "gastronomie": ["food", "restaurant", "tasting", "cuisine", "local", "savour", "tea", "plantation"],
    "wellness en spa": ["spa", "massage", "yoga", "relax", "resort", "lodge", "bubble"],
    "backpacker en budget": ["hostel", "cheap", "budget", "transport"]
}

def get_bestemmingen(activiteiten):

    bestemmingen = set()

    for a in activiteiten:
        if a["locatie"] != "Mauritius (overral)":
            bestemmingen.add(a["locatie"])

    return list(bestemmingen)




def match_bestemmingen(profiel, activiteiten, bestemmingen):

    """
    Matcht het reizigersprofiel aan de beste bestemmingen op Mauritius.
    
    Parameters:
        profiel (dict)
        activiteiten (list) 
        bestemmingen (list)
    
    Returns:
        list: top-5 bestemmingen gesorteerd op score
    """

    activiteiten_per_locatie = {}

    for a in activiteiten:
        loc = a["locatie"].strip().lower()

        if loc not in activiteiten_per_locatie:
            activiteiten_per_locatie[loc] = []

        activiteiten_per_locatie[loc].append(a)

    resultaten = []

    for bestemming in bestemmingen:

        naam = bestemming.strip().lower()

        acts = []

        for loc in activiteiten_per_locatie:
            if naam in loc:
                acts += activiteiten_per_locatie[loc]

        score = 0

        for a in acts:
            naam_activiteit = a["naam"].lower()

            for interesse in profiel["interesses"]:
                woorden = sleutelwoorden.get(interesse, [])

                for woord in woorden:
                    if woord.lower() in naam_activiteit:
                        score += 10
                        break

        for a in acts:
            if a.get("budget_type") == profiel["budget"]:
                score += 5

        label = klimaat_data.get(naam, {}).get(profiel["reisperiode"], "middelmatig")
        if label == "goed":
            score += 25
        elif label == "middelmatig":
            score += 12

        motivatie = genereer_motivatie(naam, profiel, score)

        valuta = profiel.get("valuta", "EUR")

        resultaten.append({
            "locatie": naam,
            "score": score,
            "motivatie": motivatie,
            "slaapprijs_per_nacht": f"{converteer_prijs(info['slaapprijs_per_nacht'] * 83, valuta)} {valuta}",
            "taxiprijs_per_km": f"{converteer_prijs(info['taxiprijs_per_km'] * 83, valuta)} {valuta}"
        })


    top_5 = sorted(resultaten, key=lambda x: x["score"], reverse=True)[:5]

    df = pd.DataFrame(top_5)
    df.to_csv("top_bestemmingen.csv", index=False)

    return top_5



def match_activiteiten(profiel, activiteiten):


    aanbevolen = []
    interesses = profiel["interesses"]

    for activiteit in activiteiten:
        naam = activiteit["naam"].lower()
        
        for interesse in interesses:
            sleutelwoord = sleutelwoorden.get(interesse, [])

            for woord in sleutelwoord:
                if woord.lower() in naam:
                    if not any(a["naam"] == activiteit["naam"] for a in aanbevolen):
                        aanbevolen.append(activiteit)
                        break
            
    return aanbevolen


def group_by_location(activiteiten):
    res = {}
    for a in activiteiten:
        locatie = a["locatie"]
        naam = a["naam"]

        if locatie not in res:
            res[locatie] = []

        res[locatie].append(naam)
    
    return res

def group_by_budget(activiteiten):
    res = {}
    for a in activiteiten:
        budget_type = a.get("budget_type", "niet bekend")
        naam = a["naam"]

        if budget_type not in res:
            res[budget_type] = []

        res[budget_type].append(naam)
    
    return res

def match_activiteit_op_budget(activiteiten, budget):
    for activiteit in activiteiten:
        prijs = activiteit["prijs"]
        activiteit["budget_type"] = "niet bekend"
        for budget_type, budget_range in budget.items():
            if budget_range[0] <= prijs <= budget_range[1]:
                activiteit["budget_type"] = budget_type
                break

    return activiteiten


if __name__ == "__main__":

    with open("activiteiten.json", "r", encoding="utf-8") as f:
        activiteiten_oud = json.load(f)

    with open("budget_range.json", "r", encoding="utf-8") as f:
        budget_data = json.load(f)

    profiel = reiziger_profiel()

    activiteiten_budget = match_activiteit_op_budget(activiteiten_oud, budget_data)

    activiteiten_nieuw = match_activiteiten(profiel, activiteiten_budget)

    bestemmingen = get_bestemmingen(activiteiten_nieuw)

    dic = group_by_location(activiteiten_nieuw)

    print("\nACTIVITEITEN PER LOCATIE")
    for loc, lijst in dic.items():
        print(f"\n{loc}")
        for a in lijst:
            print(" -", a)

    result = match_bestemmingen(profiel,activiteiten_nieuw, bestemmingen)
    staafdiagram(result)
    print("\nTOP BESTEMMINGEN")
    for r in result:
        print(r)


