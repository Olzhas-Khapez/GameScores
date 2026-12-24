from scores import players


def show_leaderboard():
    ranking = sorted(players.items(), key=lambda p: p[1], reverse=True)
    for place, (name, score) in enumerate(ranking, start=1):
        print(place, name, score)