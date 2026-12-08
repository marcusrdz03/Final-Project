import random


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
    "Inferno Demon": 0,
    "Frost Knight": 0,
    "Thunder Wraith": -10,
    "Storm Harpy": -15,
    "Ancient Golem": 15,
    "Celestial Guardian": 0,
    "Shadow Reaper": -20,
    "Abyssal King": -30
}


RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"


def calculate_escape_chance(player, enemy, active_statuses=None):
    """
    Calculate the player's escape probability based on
    active status ailments and the current enemy.
    """

    if active_statuses is None:
        active_statuses = player.status_effects

    statuses = [
        status
        for status in active_statuses
        if status in STATUS_ESCAPE_CHANCES
    ]

    # These ailments completely prevent escape.
    for status in ["Freeze", "Stun", "Sleep"]:

        if status in statuses:
            return 0

    # Use the lowest escape chance if multiple
    # status ailments are active.
    if statuses:

        chance = min(
            STATUS_ESCAPE_CHANCES[status]
            for status in statuses
        )

    else:

        chance = BASE_ESCAPE_CHANCE

    # Apply the enemy's escape difficulty.
    modifier = ENEMY_ESCAPE_MODIFIERS.get(
        enemy.name,
        0
    )

    chance += modifier

    # Keep the probability between 0 and 100.
    return max(0, min(100, chance))


def attempt_escape(player, enemy, active_statuses=None):
    """
    Attempt to escape combat.

    Returns True on success and False on failure.
    """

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

        print(f"{GREEN}ESCAPE SUCCESSFUL!{RESET}")

        return True

    print(f"{RED}ESCAPE FAILED!{RESET}")

    print(
        f"{RED}{enemy.name} blocks "
        f"your escape!{RESET}"
    )

    return False