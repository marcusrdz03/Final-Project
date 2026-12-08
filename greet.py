# ============================================================
# STUDENT IMPLEMENTATION FILE
# ============================================================

import sys
import random

from game_utils import Player

from elements import (
    ELEMENTS,
    ELEMENT_POWER,
    ELEMENT_EFFECTS
)

from text import (
    GREETING_MESSAGE,
    GREETING_REPEAT,
    WIZARD_STATS_MESSAGE,
    WIZARD_CHOICE_MESSAGE,
    VALID_WIZARD_CHOICES,
    WIZARD_REPEAT_MESSAGE,
    WIZARD_REROLL_MESSAGE,
    WIZARD_GAME_OVER_MESSAGE,
)

from constants import (
    STARTING_MONEY_LOW,
    STARTING_MONEY_HIGH,
    STARTING_HEALTH_LOW,
    STARTING_HEALTH_HIGH,
    STARTING_MIN_DMG_LOW,
    STARTING_MIN_DMG_HIGH,
    STARTING_MAX_DMG_LOW,
    STARTING_MAX_DMG_HIGH,
)


# Terminal colors for elemental selection.
RESET = "\033[0m"
PURPLE = "\033[95m"
GREEN = "\033[92m"
GRAY = "\033[90m"

ELEMENT_COLORS = {
    "Fire": "\033[91m",
    "Ice": "\033[96m",
    "Lightning": "\033[93m",
    "Wind": "\033[92m",
    "Earth": "\033[33m",
    "Light": "\033[97m",
    "Dark": "\033[95m",
    "Almighty": "\033[97m"
}


def check_name_validity(player_name: str) -> bool:
    """
    Check whether the player's name is valid.
    A valid player name must contain only letters.
    """

    return player_name.isalpha()


def randomize_stats() -> dict[str, int]:
    """
    Generate random starting statistics for the player.
    """

    starting_money = random.randint(
        STARTING_MONEY_LOW,
        STARTING_MONEY_HIGH
    )

    starting_health = random.randint(
        STARTING_HEALTH_LOW,
        STARTING_HEALTH_HIGH
    )

    starting_min_dmg = random.randint(
        STARTING_MIN_DMG_LOW,
        STARTING_MIN_DMG_HIGH
    )

    starting_max_dmg = random.randint(
        STARTING_MAX_DMG_LOW,
        STARTING_MAX_DMG_HIGH
    )

    return {
        "money": starting_money,
        "health": starting_health,
        "min_damage": starting_min_dmg,
        "max_damage": starting_max_dmg,
    }


def display_stats(stats: dict[str, int]):
    """
    Display the player's current randomly generated statistics.
    """

    print(WIZARD_STATS_MESSAGE)

    print(f"Starting Money: {stats['money']}")
    print(f"Starting Health: {stats['health']}")
    print(f"Minimum Damage: {stats['min_damage']}")
    print(f"Maximum Damage: {stats['max_damage']}")


def wizard_reroll(player_name: str) -> dict[str, int]:
    """
    Allow the player to accept or reroll starting statistics.
    Each reroll consumes one remaining letter.
    """

    letters_remaining = len(player_name)

    stats = randomize_stats()

    while True:

        display_stats(stats)

        print(f"\nLetters remaining: {letters_remaining}")

        choice = input(WIZARD_CHOICE_MESSAGE)

        while choice not in VALID_WIZARD_CHOICES:
            choice = input(WIZARD_REPEAT_MESSAGE)

        if choice == "1":
            return stats

        letters_remaining -= 1

        print(WIZARD_REROLL_MESSAGE)

        if letters_remaining == 0:

            print(WIZARD_GAME_OVER_MESSAGE)

            input("Press Enter to exit...")

            sys.exit()

        stats = randomize_stats()


#######################################################
# ELEMENTAL SELECTION
#######################################################

def choose_starting_element():
    """
    Allow the player to select one starting elemental skill.
    Almighty cannot be selected as a starting element.
    """

    available_elements = []

    for element in ELEMENTS:

        if element != "Almighty":
            available_elements.append(element)

    print()
    print(f"{PURPLE}{'=' * 55}{RESET}")
    print(f"{PURPLE}          AWAKEN YOUR ELEMENTAL POWER{RESET}")
    print(f"{PURPLE}{'=' * 55}{RESET}")

    print("\nThe wizard studies you carefully.")
    print('"I sense a hidden power within your soul..."')
    print('"Choose the element that will guide your journey."')

    print()

    for index, element in enumerate(
        available_elements,
        start=1
    ):

        power = ELEMENT_POWER[element]

        status, chance = ELEMENT_EFFECTS[element]

        color = ELEMENT_COLORS[element]

        print(
            f"{color}[{index}] {element} "
            f"| Power: {power} "
            f"| {status}: {chance}%{RESET}"
        )

    print(
        f"{GRAY}[LOCKED] Almighty "
        f"| Available later in the store{RESET}"
    )

    valid_choices = [
        str(number)
        for number in range(
            1,
            len(available_elements) + 1
        )
    ]

    choice = input("\nChoose your starting element: ")

    while choice not in valid_choices:

        choice = input(
            "Invalid element. Please choose 1-7: "
        )

    selected_element = available_elements[
        int(choice) - 1
    ]

    color = ELEMENT_COLORS[selected_element]

    print()
    print(
        f"{color}Elemental power awakened: "
        f"{selected_element}!{RESET}"
    )

    print(
        f"{GREEN}You have learned "
        f"{selected_element}!{RESET}"
    )

    input("\nPress Enter to begin your adventure...")

    return selected_element


#######################################################
# CHARACTER CREATION
#######################################################

def initialize_player() -> Player:
    """
    Create the player's character, generate starting
    statistics, and select one starting elemental skill.
    """

    player_name = input(GREETING_MESSAGE)

    is_name_valid = check_name_validity(player_name)

    while not is_name_valid:

        player_name = input(GREETING_REPEAT)

        is_name_valid = check_name_validity(
            player_name
        )

    # Generate and accept starting statistics.
    stats = wizard_reroll(player_name)

    # Create the Player object.
    player = Player(
        name=player_name,
        money=stats["money"],
        max_health=stats["health"],
        min_damage=stats["min_damage"],
        max_damage=stats["max_damage"],
    )

    # Allow the player to select their starting element.
    starting_element = choose_starting_element()

    # Replace the default skills with the chosen element.
    player.skills = [starting_element]

    return player