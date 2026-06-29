from flask import Flask, request, jsonify
from matching import match_bestemmingen, match_activiteiten, match_activiteit_op_budget, get_bestemmingen
import json

app = Flask(__name__)

with open("activiteiten.json", "r", encoding="utf-8") as f:
    activiteiten = json.load(f)

with open("budget_range.json", "r", encoding="utf-8") as f:
    budget_range = json.load(f)

INTERESSE_MAPPING = {
    "Zon & Zee": "zon en zee",
    "Avontuur": "avontuur",
    "Cultuur & Geschiedenis": "cultuur en geschiedenis",
    "Natuur & Wildlife": "natuur en wildlife",
    "Stedentrip": "stedentrip",
    "Gastronomie": "gastronomie",
    "Wellness & Spa": "wellness en spa",
    "Backpacker & Budget": "backpacker en budget"
}




@app.route("/match", methods=["POST"])
def match():
    try:
        profiel = request.json
        print("Profiel ontvangen:", profiel)
        profiel["interesses"] = [INTERESSE_MAPPING.get(i, i) for i in profiel.get("interesses", [])]
        print("Interesses na mapping:", profiel["interesses"])
        
        activiteiten_budget = match_activiteit_op_budget(activiteiten, budget_range)
        activiteiten_nieuw = match_activiteiten(profiel, activiteiten_budget)
        print("Activiteiten gevonden:", len(activiteiten_nieuw))
        bestemmingen = get_bestemmingen(activiteiten_nieuw)
        print("Bestemmingen:", bestemmingen)
        top_5 = match_bestemmingen(profiel, activiteiten_nieuw, bestemmingen)
        print("Top 5:", top_5)

        top_5_clean = []
        for r in top_5:
            top_5_clean.append({
                "locatie": r["locatie"],
                "score": r["score"],
                "motivatie": r["motivatie"],
                "slaapprijs": r["slaapprijs_per_nacht"],
                "taxiprijs": r["taxiprijs_per_km"]
            })

        return jsonify(top_5_clean)
        
    except Exception as e:
        print("FOUT:", e)
        return jsonify([]), 500

if __name__ == "__main__":
    app.run(port=5000)