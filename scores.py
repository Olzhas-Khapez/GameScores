players = {}


def add_player(name):
    players[name] = 0


def add_points(name, points):
    if points < 0:
        print("Қате: теріс ұпай қосуға болмайды")
        return
    players[name] = players[name] + points