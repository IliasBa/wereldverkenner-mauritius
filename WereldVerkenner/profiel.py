print("Welkom bij WereldVerkenner. De beste manier om de wereld echt te verkennen!")
maanden = {
        "1": "januari",
        "2": "februari",
        "3": "maart",
        "4": "april",
        "5": "mei",
        "6": "juni",
        "7": "juli",
        "8": "augustus",
        "9": "september",
        "10": "oktober",
        "11": "november",
        "12": "december"
}

seizoenen = {
    "1": "herfst",
    "2": "winter",
    "3": "lente",
    "4": "zomer"
}

interesse_opties = {
    "1": "zon en zee",
    "2": "avontuur",
    "3": "cultuur en geschiedenis",
    "4": "natuur en wildlife",
    "5": "stedentrip",
    "6": "gastronomie",
    "7": "wellness en spa",
    "8": "backpacker en budget"
}

gezelschap = {
    "1": "solo",
    "2": "koppel",
    "3": "gezin met kinderen",
    "4": "vriendengroep"
}

mobi = {
    "1": "auto huren",
    "2": "openbaar vervoer",
    "3": "fiets"
    # "4": "scooter"
}

def budget():
    while True:
        print("\nWat is je budgettype? Kies uit:")
        print("1. Backpack")
        print("2. Mid-range")
        print("3. Luxe")

        nummer = input("Kies een getal (1-3)")

        if nummer == "1":
            return "backpack"
        elif nummer == "2":
            return "mid-range"
        elif nummer == "3":
            return "luxe"
        else:
            print("Ongeldige keuze, probeer opnieuw.")

    
def periode():
    while True:
        keuze = input("\nWil je reizen per maand of seizoen? (1=maand, 2=seizoen):")

        if keuze == "1":
            return maand_kiezen()
        elif keuze == "2":
            return seizoen_kiezen()

        else:
            print("Keuze niet duidelijk. Kies uit 'maanden' of 'seizoenen'")


def maand_kiezen():
    while True:
        print("Je koos voor maanden. In welke maanden wil je reizen?")
        for nummer, naam in maanden.items():
            print(f"{nummer}. {naam}")
        
        maand = input("Kies een nummer (1-12): ")

        if maand in maanden:
            return maanden[maand]
        else:
            print("Maand niet duidelijk. Geef de nummer van de maand waain je wilt reizen")



def seizoen_kiezen():
    while True:
        print("Je koos voor seizoenen. In welke seizoen wil je reizen?")

        for nummer, naam in seizoenen.items():
            print(f"{nummer}. {naam}")

        seizoen = input("Kies een nummer (1-4): ")

        if seizoen in seizoenen:
            return seizoenen[seizoen]
        else:
            print("Seizoen niet duidelijk. Geef de naam van de Seizoen waain je wilt reizen")

def reisduur():
    while True:
        reisduur = input("Geef het aantal dagen dat je weg wilt.")
        if reisduur.isdigit():
            if int(reisduur) > 0:
                reisduur = int(reisduur)
                return reisduur
            else:
                print("reisduur kan niet 0 zijn.")
        else:
            print("Foutieve input. Geef een geldig getal.")

def interesses():
    while True:
        print("\nKies je interesses:")
        
        for nummer, naam in interesse_opties.items():
            print(f"{nummer}. {naam}")
        
        keuze = input("Kies de nummers van jouw interesses. (gescheiden door komma's)")
        keuzes = keuze.split(",")
        geldig = True
        interesses = []

        for k in keuzes:
            k = k.strip()
            if k in interesse_opties:
                interesses.append(interesse_opties[k])
            else:
                print("Ongeldige keuze, probeer opnieuw.")
                geldig = False
                break
        
        if geldig:
            return interesses
        
def reisgezelschap():
    while True:
        print("\nKies je reisgezelschap:")
        
        for nummer, naam in gezelschap.items():
            print(f"{nummer}. {naam}")

        keuze = input("Kies de nummer dat jouw reisgezelschap beschrijft.")

        if keuze in gezelschap:
            return gezelschap[keuze]
        else:
            print("Ongeldige getal. Kies één van de aangegeven opties.")

def mobiliteit():
    while True:
        print("\nHoe ben je van plan jezelf te verplaatsen:")

        for nummer, naam in mobi.items():
            print(f"{nummer}. {naam}")
        
        keuze = input("kies de nummer dat jouw mobiliteit het beste beschrijft.")

        if keuze in mobi:
            return mobi[keuze]
        else:
            print("Ongeldige getal. Kies één van de aangegeven opties.")



def valuta_kiezen():
    valuta_opties = {"1": "EUR", "2": "USD", "3": "GBP"}
    while True:
        print("\nIn welke valuta wil je prijzen zien?")

        for k, v in valuta_opties.items():
            print(f"{k}. {v}")

        keuze = input("Kies een nummer: ")

        if keuze in valuta_opties:
            return valuta_opties[keuze]
        

        print("Ongeldige keuze.")

        






def reiziger_profiel():
    """
    Verzamelt alle gegevens van de reizigerprofiel.


    Returns:
        Dictionary van alle criteria van de reiziger.
    """

    return {"budget": budget(),
            "reisperiode": periode(),
            "reisduur": reisduur(),
            "interesses": interesses(),
            "reisgezelschap": reisgezelschap(),
            "mobiliteit": mobiliteit(),
            "valuta": valuta_kiezen()
            }
