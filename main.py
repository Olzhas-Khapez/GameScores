from scores import add_player, add_points
from leaderboard import show_leaderboard

for name in ["Olzhas", "Aruzhan", "Dias", "Madina", "Timur"]:
    add_player(name)

add_points("Olzhas", 120)
add_points("Aruzhan", 150)
add_points("Dias", 90)
add_points("Madina", 200)
add_points("Timur", 60)
add_points("Dias", -50)

show_leaderboard()