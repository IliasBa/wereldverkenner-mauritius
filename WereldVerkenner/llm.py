import requests

def genereer_motivatie(bestemming, profiel, score):
    prompt = f"""
    Geef een korte motivatie (max 2 zinnen) waarom {bestemming} een goede reisbestemming is 
    voor iemand met deze kenmerken:
    - Budget: {profiel["budget"]}
    - Interesses: {profiel["interesses"]}
    - Reisgezelschap: {profiel["reisgezelschap"]}
    - Reisperiode: {profiel["reisperiode"]}
    - Matchscore: {score}/100
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()
    return data["response"]



def genereer_beschrijving(activiteit_naam, locatie):
    prompt = f"Geef een korte beschrijving (max 1 zin) van de activiteit '{activiteit_naam}' in {locatie} op Mauritius."
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()
    return data["response"]


def genereer_beoordeling(activiteit_naam, locatie):
    prompt = f"Geef een beoordeling van 1 tot 5 (enkel een getal, niets anders) voor de activiteit '{activiteit_naam}' in {locatie} op Mauritius."
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()
    try:
        return float(data["response"].strip())
    except:
        return 3.0  
    
def genereer_seizoenstip(regio, seizoen, score):
    prompt = f"Geef een korte reistip (max 2 zinnen) voor {regio} op Mauritius in het {seizoen}. De reisbaarheidsindex is {score}/100."
    
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )
    data = response.json()
    return data["response"]
    
if __name__ == "__main__":
    profiel = {
        "budget": "mid-range",
        "interesses": ["zon en zee", "avontuur"],
        "reisgezelschap": "koppel",
        "reisperiode": "juli"
    }
    print(genereer_motivatie("Grand Baie", profiel, 75))

