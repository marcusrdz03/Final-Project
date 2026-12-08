import random


#######################################################
# ESCAPE SETTINGS
#######################################################

BASE_ESCAPE_CHANCE = 70

STATUS_ESCAPE_CHANCES = {
    "Burn": 60,
    "Freeze": 0,
    "Shock": 30,
    "Confusion": 40,
    "Stun": 0,
    "Sleep": 0,
    "Anxiety": 90
}

ENEMY_ESCAPE_MODIFIERS = {
    "Flame Slime": 10,
    "Frost Knight": 0,
    "Storm Harpy": -15,
    "Forest Imp": -5,
    "Inferno Demon": 0,
    "Thunder Wraith": -10,
    "Venom Spider": -15,
    "Ancient Golem": 15,
    "Phantom Samurai": -15,
    "Crystal Serpent": -10,
    "Celestial Guardian": 0,
    "Volcanic Titan": 10,
    "Shadow Reaper": -20,
    "Thunder Dragon": -20,
    "Fallen Angel": -10,
    "Frost Leviathan": -10,
    "Chaos Sorcerer": -20,
    "Void Behemoth": 5,
    "Seraph of Judgment": -25,
    "Abyssal King": -30
}


#######################################################
# TERMINAL COLORS
#######################################################

RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"


#######################################################
# ESCAPE CALCULATIONS
#######################################################

def calculate_escape_chance(
    player,
    enemy,
    active_statuses=None
):

    if active_statuses is None:

        active_statuses = player.status_effects

    statuses = [
        status
        for status in active_statuses
        if status in STATUS_ESCAPE_CHANCES
    ]

    # Immobilizing ailments always prevent escape.
    for status in ["Freeze", "Stun", "Sleep"]:

        if status in statuses:

            return 0

    # Use the lowest applicable status escape chance.
    if statuses:

        chance = min(
            STATUS_ESCAPE_CHANCES[status]
            for status in statuses
        )

    else:

        chance = BASE_ESCAPE_CHANCE

    # Apply the enemy's natural escape difficulty.
    enemy_modifier = getattr(
        enemy,
        "escape_modifier",
        ENEMY_ESCAPE_MODIFIERS.get(enemy.name, 0)
    )

    chance += enemy_modifier

    # Apply relative level difficulty.
    level_difference = enemy.level - player.level

    level_modifier = -10 * level_difference

    chance += level_modifier

    # Keep probability between 0% and 100%.
    return max(0, min(100, chance))


#######################################################
# ESCAPE ATTEMPT
#######################################################

def attempt_escape(
    player,
    enemy,
    active_statuses=None
):

    chance = calculate_escape_chance(
        player,
        enemy,
        active_statuses
    )

    print(f"\n{YELLOW}You attempt to escape...{RESET}")

    print(f"Escape probability: {chance}%")

    if chance == 0:

        print(
            f"{RED}You are unable to escape!{RESET}"
        )

        return False

    roll = random.randint(1, 100)

    if roll <= chance:

        print(
            f"{GREEN}ESCAPE SUCCESSFUL!{RESET}"
        )

        return True

    print(f"{RED}ESCAPE FAILED!{RESET}")

    print(
        f"{RED}{enemy.name} blocks "
        f"your escape!{RESET}"
    )

    return False