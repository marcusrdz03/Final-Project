RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
PURPLE = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
GRAY = "\033[90m"
ORANGE = "\033[38;5;208m"
BROWN = "\033[33m"


#######################################################
# ENEMY ASCII ART
#######################################################

ENEMY_ART = {

    "Flame Slime": r"""
           (    )
            )  (
          .------.
         /        \
        /  o    o  \
       |      w     |
       |            |
        \__________/
         ~~~~~~~~~~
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

    "Forest Imp": r"""
           /\   /\
          /  \_/  \
         |  o   o  |
         |    w    |
          \_______/
         __/|   |\__
        /   |   |   \
           /_____\
            /   \
           /     \
    """,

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

    "Venom Spider": r"""
          /\     /\
         /  \___/  \
     ___/  (o o)    \___
    /       \V/         \
    \___  /-----\   ____/
        \/       \_/
        |  _____  |
       /  /     \  \
      /__/       \__\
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

    "Phantom Samurai": r"""
            /\
        ___/  \___
       /__________\
         | o  o |
         |______|
      ___/|    |\___
     /    |    |    \
         /|____|\   /\
        / |    | \  ||
          /____\    ||
         /      \   ||
    """,

    "Crystal Serpent": r"""
             /\
            /  \
           /o  o\
           \_VV_/
              \
               \____
           ____/    \
          /          |
          \___       /
              \_____/
               /  \
              /____\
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

    "Volcanic Titan": r"""
         )   )   (
        (   (     )
        ___________
       |  ^     ^  |
       |    ___    |
       |___________|
      /|  /\/\ /\  |\
     / |  \  \/ /  | \
    |  |   \___/   |  |
    |__|___________|__|
         /       \
        /_________\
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

    "Thunder Dragon": r"""
        /\         /\
       /  \_______/  \
      /    / o o \    \
     /____/   V   \____\
          \  ___  /
           \/   \/
            /   \
        ___/     \___
       /   /     \   \
      /___/       \___\
             /\/
            /
    """,

    "Fallen Angel": r"""
             ____
            /____\
               \
        \    (X X)    /
         \\   \_/   //
          \\__| |__//
           \  | |  /
            \ | | /
              | |
             /___\
            /     \
    """,

    "Frost Leviathan": r"""
           /\        /\
          /  \______/  \
         |   O      O   |
         \      VV      /
          \____________/
             /     \
       _____/       \_____
      /                   \
     /    ______________   \
     \___/              \__/
             ~~~~~~~
    """,

    "Chaos Sorcerer": r"""
               *
              /\
             /  \
            /____\
           | o  o |
           |  --  |
            \____/
         ___/    \___
        /     **     \
       /      **      \   *
      /________________\  |
                          |
                          |
    """,

    "Void Behemoth": r"""
           .---------.
          /  _______  \
         |  /       \  |
         | |    O    | |
         |  \_______/  |
       __\_____________/__
      /    |       |      \
     |     | VOID  |       |
     |_____|_______|_______|
          /         \
         /___________\
    """,

    "Seraph of Judgment": r"""
               _____
              /_____\
          \      *      /
       \   \\  (O O)  //   /
        \\  \\  \_/  //  //
         \\__\\_|_|_//__//
          \     | |     /
           \    | |    /
               /___\
              /_____\
                 *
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


#######################################################
# ENEMY ELEMENTAL COLORS
#######################################################

ENEMY_COLORS = {
    "Flame Slime": RED,
    "Frost Knight": CYAN,
    "Storm Harpy": GREEN,
    "Forest Imp": GREEN,
    "Inferno Demon": RED,
    "Thunder Wraith": YELLOW,
    "Venom Spider": PURPLE,
    "Ancient Golem": BROWN,
    "Phantom Samurai": PURPLE,
    "Crystal Serpent": CYAN,
    "Celestial Guardian": WHITE,
    "Volcanic Titan": ORANGE,
    "Shadow Reaper": PURPLE,
    "Thunder Dragon": YELLOW,
    "Fallen Angel": GRAY,
    "Frost Leviathan": CYAN,
    "Chaos Sorcerer": PURPLE,
    "Void Behemoth": PURPLE,
    "Seraph of Judgment": WHITE,
    "Abyssal King": PURPLE
}


#######################################################
# ENEMY DIFFICULTY
#######################################################

def get_enemy_difficulty(player, enemy):

    if enemy.is_boss:
        return "BOSS ENCOUNTER", PURPLE

    difference = enemy.level - player.level

    if difference <= -2:
        return "TRIVIAL", GRAY

    elif difference == -1:
        return "EASY", GREEN

    elif difference == 0:
        return "EQUAL LEVEL", YELLOW

    elif difference == 1:
        return "CHALLENGING", ORANGE

    else:
        return "DANGEROUS", RED


#######################################################
# DISPLAY ENEMY ART
#######################################################

def display_enemy_art(enemy_name):

    art = ENEMY_ART.get(enemy_name, "")
    color = ENEMY_COLORS.get(enemy_name, WHITE)

    print(color + art + RESET)


#######################################################
# DISPLAY FULL ENCOUNTER
#######################################################

def display_encounter(player, enemy):

    difficulty, difficulty_color = (
        get_enemy_difficulty(player, enemy)
    )

    print()
    print(difficulty_color + "=" * 55 + RESET)

    title = f"A WILD {enemy.name.upper()} APPEARS!"

    print(
        difficulty_color
        + title.center(55)
        + RESET
    )

    print(
        difficulty_color
        + f"LEVEL {enemy.level} - {difficulty}".center(55)
        + RESET
    )

    display_enemy_art(enemy.name)

    print(f"Your Level: {player.level}")
    print(f"Enemy Level: {enemy.level}")

    print(
        f"Difficulty: "
        f"{difficulty_color}{difficulty}{RESET}"
    )

    print(difficulty_color + "=" * 55 + RESET)