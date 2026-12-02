import json

filename = 'leaderboard.json'

def load_score():
    """Reads the file and checks if it exists, saves data as a list"""
    open(filename, 'a', encoding="utf-8").close()

    with open(filename, 'r', encoding="utf-8") as file:
        text = file.read()
    data = json.loads(text) if text else {}
    return list(data.values())


def score_storage (playerName, score):
    """Stores name and score as a lists in value of the dictionary in JSON file"""
    scores = load_score()
    scores.append([playerName, score])
    topScores = sorted(scores, key=lambda sort: sort[1], reverse=True)[:7]
    
    ranked = {}
    for index, sort in enumerate(topScores, start=1):
        ranked[index] = sort
        
    with open(filename, 'w', encoding="utf-8") as file:
        json.dump(ranked, file)

def leader_board():
    """"Main of the scoreboard"""
    return load_score()
