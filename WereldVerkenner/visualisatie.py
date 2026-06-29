import matplotlib.pyplot as plt



def staafdiagram(top_5):
    
    locaties = []
    scores = []

    for r in top_5:
        locaties.append(r["locatie"])
        scores.append(r["score"])

    plt.bar(locaties, scores)
    plt.title("Top bestemmingen Mauritius")
    plt.xlabel("Bestemming")
    plt.ylabel("Score")
    plt.show()

if __name__ == "__main__":
    # test data
    top_5 = [
        {"locatie": "Chamarel", "score": 47},
        {"locatie": "Le Morne Peninsula", "score": 27},
    ]
    staafdiagram(top_5)