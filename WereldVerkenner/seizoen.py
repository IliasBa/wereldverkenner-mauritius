import matplotlib.pyplot as plt
import json
from klimaat import get_coordinaten, get_klimaat_data
from config import API_KEY
from llm import genereer_seizoenstip


seizoenen = {
    "lente": ["maart", "april", "mei"],
    "zomer": ["juni", "juli", "augustus"],
    "herfst": ["september", "oktober", "november"],
    "winter": ["december", "januari", "februari"]
}

with open("klimaat.json", "r", encoding="utf-8") as f:
    klimaat_data = json.load(f)

with open("evenementen.json", "r", encoding="utf-8") as f:
    evenementen = json.load(f)

def label_naar_score(label):
    if label == "goed":
        return 2
    elif label == "middelmatig":
        return 1
    else:
        return 0

def reisseizoen_analyse(regio, profiel=None):

    """
    Analyseert het reisseizoen voor een regio.
    
    Parameters:
        regio (string)
        profiel (dict)
    
    Returns:
        Grafiek en AI gegenereerde beschrijving
    """

    maanden = ["januari", "februari", "maart", "april", "mei", "juni",
               "juli", "augustus", "september", "oktober", "november", "december"]
    
    labels = []
    
    for maand in maanden:
        label = klimaat_data.get(regio, {}).get(maand, "middelmatig")
        labels.append(label)

    scores = [label_naar_score(l) for l in labels]

    plt.figure(figsize=(10, 5))
    plt.plot(maanden, scores, marker="o", color="blue", label="Reisbaarheidsindex")

    if profiel:
        for i, label in enumerate(labels):
            if label == "goed":
                plt.axvspan(i - 0.5, i + 0.5, alpha=0.2, color="green")
    
    for i, maand in enumerate(maanden):
        if maand in evenementen:
            for evenement in evenementen[maand]:
                plt.axvline(x=i, color="red", linestyle="--", alpha=0.5)

    evenementen_tekst = ""
    for maand, events in evenementen.items():
        evenementen_tekst += f"{maand}: {', '.join(events)}\n"

    plt.figtext(0.1, -0.1, evenementen_tekst, fontsize=7, wrap=True)

    plt.xticks(rotation=45)
    plt.title(f"Reisseizoen analyse - {regio}")
    plt.ylabel("Reisbaarheid (0=slecht, 1=middelmatig, 2=goed)")
    plt.legend()
    plt.tight_layout()
    plt.show()

    for seizoen, maanden_seizoen in seizoenen.items():
        gemiddelde_score = sum([label_naar_score(klimaat_data.get(regio, {}).get(m, "middelmatig")) for m in maanden_seizoen]) / 3
        tip = genereer_seizoenstip(regio, profiel or {}, gemiddelde_score * 50)
        print(f"\n{seizoen.upper()}: {tip}")
    
    print(labels)

if __name__ == "__main__":
    profiel = {"interesses": ["zon en zee", "avontuur"]}
    reisseizoen_analyse("Grand Baie", profiel=profiel)
