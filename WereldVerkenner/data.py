from webscraping import things_to_do, budget
from klimaat import klimaat_processing
import json
from webscraping import get_info
from llm import genereer_beschrijving, genereer_beoordeling
from webscraping import get_evenementen



activiteiten = things_to_do()

with open("activiteiten.json", "w", encoding="utf-8") as file:
    json.dump(activiteiten, file, indent=4)

budget_range = budget()

with open("budget_range.json", "w", encoding="utf-8") as f:
    json.dump(budget_range, f, indent=4)

from klimaat import klimaat_processing

klimaat = klimaat_processing()
with open("klimaat.json", "w", encoding="utf-8") as f:
    json.dump(klimaat, f, indent=4)


info = get_info()
with open("info.json", "w", encoding="utf-8") as f:
    json.dump(info, f, indent=4)



for activiteit in activiteiten:
    naam = activiteit["naam"]
    locatie = activiteit["locatie"]
    activiteit["beschrijving"] = genereer_beschrijving(naam, locatie)
    activiteit["beoordeling"] = genereer_beoordeling(naam, locatie)

with open("activiteiten_uitgebreid.json", "w", encoding="utf-8") as f:
    json.dump(activiteiten, f, indent=4, ensure_ascii=False)


evenementen = get_evenementen()
with open("evenementen.json", "w", encoding="utf-8") as f:
    json.dump(evenementen, f, indent=4, ensure_ascii=False)