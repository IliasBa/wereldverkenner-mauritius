from kaart import get_categorie
import json
from matching import match_activiteit_op_budget
from seizoen import label_naar_score
import pandas as pd

with open("activiteiten.json", "r", encoding="utf-8") as f:
    activiteiten = json.load(f)

with open("activiteiten_uitgebreid.json", "r", encoding="utf-8") as f:
    uitgebreid = json.load(f)

with open("budget_range.json", "r", encoding="utf-8") as f:
    budget_range = json.load(f)

with open("klimaat.json", "r", encoding="utf-8") as f:
    klimaat = json.load(f)

def aantal_act_per_categorie():
    teller = {}

    for activiteit in activiteiten:

        categorie = get_categorie(activiteit["naam"])

        if categorie not in teller:
            teller[categorie] = 1
        else:
            teller[categorie] += 1
    
    return teller

def beoordeling_per_regio():
    som = {}

    for a in uitgebreid:
        regio = a["locatie"]
        beoordeling = a["beoordeling"]

        if regio not in som:
            som[regio] = []
            som[regio].append(beoordeling)
        else:
            som[regio].append(beoordeling)

    resultaat = {}

    for regio, beoordelingen in som.items():
        resultaat[regio] = round( sum(beoordelingen) / len(beoordelingen) )

    return resultaat

def budgetverdeling():
    teller = {}
    
    activiteiten_met_budget = match_activiteit_op_budget(uitgebreid, budget_range)
    
    for a in activiteiten_met_budget:
        budget_type = a.get("budget_type", "niet bekend")
        
        if budget_type not in teller:
            teller[budget_type] = 1

        else: 
            teller[budget_type] += 1
    
    return teller

def populariteit_per_seizoen():
    seizoenen = {
        "lente": ["maart", "april", "mei"],
        "zomer": ["juni", "juli", "augustus"],
        "herfst": ["september", "oktober", "november"],
        "winter": ["december", "januari", "februari"]
    }
    
    resultaat = {}
    
    for seizoen, maanden in seizoenen.items():
        scores = []
        for locatie, maand_data in klimaat.items():
            for maand in maanden:
                label = maand_data.get(maand, "middelmatig")
                scores.append(label_naar_score(label))
        
        resultaat[seizoen] = round( sum(scores) / len(scores) )
    
    return resultaat

def must_sees_vs_hidden_gems():

    resultaat = {
        "must see": [],
        "hidden gems": []
    }

    for a in uitgebreid:
        naam = a["naam"]
        beoordeling = a["beoordeling"]
        prijs = a["prijs"]

        if naam not in ["must see"] and naam not in resultaat["hidden gems"]:
            if beoordeling >= 4 and prijs >= 50:

                resultaat["must see"].append(naam)

            elif beoordeling >= 4 and prijs < 50:

                resultaat["hidden gems"].append(naam)

    return resultaat

def land_dashboard_data(profiel=None):

    """
    Zet alle data om in csv bestanden en checkt de kwaliteit.
    
    Parameter:
        profiel (dict)
    
    Returns:
        kwaliteitscheck
    """

    kwaliteitscheck()

    categorie = aantal_act_per_categorie()
    beoordelingen = beoordeling_per_regio()
    budget = budgetverdeling()
    seizoen = populariteit_per_seizoen()
    gems = must_sees_vs_hidden_gems()

    pd.DataFrame(list(categorie.items()), columns=["categorie", "aantal"]).to_csv("categorieen.csv", index=False)
    pd.DataFrame(list(beoordelingen.items()), columns=["regio", "beoordeling"]).to_csv("beoordelingen.csv", index=False)
    pd.DataFrame(budget.items(), columns=["budget", "aantal"]).to_csv("budget.csv", index=False)
    pd.DataFrame(list(seizoen.items()), columns=["seizoen", "score"]).to_csv("seizoenen.csv", index=False)
    pd.DataFrame(gems["must see"], columns=["must_see"]).to_csv("must_sees.csv", index=False)
    pd.DataFrame(gems["hidden gems"], columns=["hidden_gems"]).to_csv("hidden_gems.csv", index=False)

    print("CSV exports klaar!")          

def kwaliteitscheck():
    waarschuwingen = []

    for a in uitgebreid:
        if not a.get("beschrijving"):
            waarschuwingen.append(f"Ontbrekende beschrijving: {a['naam']}")
        if not a.get("beoordeling"):
            waarschuwingen.append(f"Ontbrekende beoordeling: {a['naam']}")
        if a.get("prijs", 0) > 500:
            waarschuwingen.append(f"Outlier prijs: {a['naam']} - €{a['prijs']}")

    if waarschuwingen:
        for w in waarschuwingen:
            print(w)
    else:
        print("Kwaliteitscheck OK - geen problemen gevonden")



if __name__ == "__main__":
    land_dashboard_data()
