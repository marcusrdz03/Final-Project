ENEMY_ART = {
    "Inferno Demon": r"""
          )       (
         (  .---.  )
          \/     \/
          | ^   ^ |
          |   V   |
          \ \___/ /
        ___\_____/___
       /     FIRE    \
      /_______________\
    """,

    "Frost Knight": r"""
          _______
         /_______\
         | [] [] |
         |   |   |
         \_______/
        /|       |\
       / |  ICE  | \   /\
      /  |_______|  \  ||
         /       \     ||
        /_________\    ||
    """,

    "Thunder Wraith": r"""
           .-----.
          /       \
         |  O   O  |
         |    ~    |
          \       /
       /\/ \     / /\/
           /  /\/
          /__/
            /
           /
    """,

    "Storm Harpy": r"""
      \                   /
       \\      ___      //
        \\    (o o)    //
         \\____\V/____//
          \           /
           \_________/
              /   \
             /     \
            ^       ^
    """,

    "Ancient Golem": r"""
          __________
         |  O    O  |
         |    __    |
         |__________|
       ___|________|___
      |   |        |   |
      |   | EARTH  |   |
      |___|________|___|
          |  |  |  |
          |__|  |__|
    """,

    "Celestial Guardian": r"""
             _____
           /       \
           \_______/
              ___
       \     (o o)     /
        \\    \_/    //
         \\___| |___//
          \   | |   /
           \  | |  /
              / \
             /___\
    """,

    "Shadow Reaper": r"""
             /\
            /  \
           /____\
          /|    |\
         / |o  o| \
        /  \____/  \
       /            \    ______
      /              \  /     /
     /________________\/     /
                       |
                       |
    """,

    "Abyssal King": r"""
          /\  /\  /\
         /  \/  \/  \
        |____________|
        |  O      O  |
        |     <>     |
        \    ____    /
         \__________/
       ___/        \___
      /     ABYSS      \
     /__________________\
         |          |
         |__________|
    """
}


ENEMY_COLORS = {
    "Inferno Demon": "\033[91m",
    "Frost Knight": "\033[96m",
    "Thunder Wraith": "\033[93m",
    "Storm Harpy": "\033[92m",
    "Ancient Golem": "\033[33m",
    "Celestial Guardian": "\033[97m",
    "Shadow Reaper": "\033[95m",
    "Abyssal King": "\033[95m"
}


def display_enemy_art(enemy_name):

    art = ENEMY_ART.get(enemy_name, "")
    color = ENEMY_COLORS.get(enemy_name, "\033[97m")

    print(color + art + "\033[0m")