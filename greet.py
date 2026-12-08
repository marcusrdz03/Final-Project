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

from healing import (
    ELEMENT_MP_COSTS,
    HEALING_SPELLS,
    display_mana_bar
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
    STARTING_MIN_DMG_LOW,
    STARTING_MIN_DMG_HIGH,
    STARTING_MAX_DMG_LOW,
    STARTING_MAX_DMG_HIGH,
)


#######################################################
# STARTING STATISTICS
#######################################################

STARTING_HEALTH_LOW = 20
STARTING_HEALTH_HIGH = 25


#######################################################
# TERMINAL COLORS
#######################################################

RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
PURPLE = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
GRAY = "\033[90m"


ELEMENT_COLORS = {
    "Fire": RED,
    "Ice": CYAN,
    "Lightning": YELLOW,
    "Wind": GREEN,
    "Earth": "\033[33m",
    "Light": WHITE,
    "Dark": PURPLE,
    "Almighty": WHITE
}


#######################################################
# GAME INTRODUCTION
#######################################################

def display_introduction():

    print()

    print(YELLOW)

    print(r"""
          =====================================
           ROCK, PAPER, SCISSORS ADVENTURE
          =====================================

                    *       *       *
                    |\     /|\     /|
                    | \___/ | \___/ |
                    |               |
                    |  O    O    O  |
                    |_______________|

                THE CROWN OF THE THREE HANDS
    """)

    print(RESET)

    print(
        "Long ago, the Crown of the Three Hands "
        "maintained balance throughout the kingdom."
    )

    print(
        "But a powerful enemy known as the Abyssal King "
        "has awakened from the darkness."
    )

    print()

    print(
        "Monsters now roam the battlefield, "
        "wielding mysterious elemental powers."
    )

    print(
        "Only a legendary adventurer can defeat "
        "the Abyssal King and reclaim the Crown."
    )

    print()

    print(f"{YELLOW}YOUR OBJECTIVES{RESET}")
    print("-" * 55)

    print("1. Master elemental and physical combat.")
    print("2. Grow stronger and reach Level 7.")
    print("3. Defeat the Abyssal King.")
    print("4. Obtain 75 gold.")
    print("5. Purchase the Crown of the Three Hands.")

    print()

    input("Press Enter to begin your journey...")


#######################################################
# NAME VALIDATION
#######################################################

def check_name_validity(player_name: str) -> bool:

    """
    A valid player name must contain only letters.
    """

    return player_name.isalpha()


#######################################################
# RANDOM STARTING STATISTICS
#######################################################

def randomize_stats() -> dict[str, int]:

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
        "max_damage": starting_max_dmg
    }


#######################################################
# WIZARD STAT DISPLAY
#######################################################

def display_stats(stats: dict[str, int]):

    print(WIZARD_STATS_MESSAGE)

    print()
    print(f"{PURPLE}STARTING CHARACTER STATS{RESET}")
    print("-" * 55)

    print(f"{PURPLE}Starting Level: 1{RESET}")
    print(f"{PURPLE}Starting XP: 0{RESET}")

    print(
        f"{YELLOW}Starting Gold: "
        f"{stats['money']}{RESET}"
    )

    print(
        f"{GREEN}Starting HP: "
        f"{stats['health']}{RESET}"
    )

    print(f"{BLUE}Starting MP: 30{RESET}")

    print(
        f"Minimum Damage: "
        f"{stats['min_damage']}"
    )

    print(
        f"Maximum Damage: "
        f"{stats['max_damage']}"
    )

    print(
        f"{GREEN}Starting Healing Spell: Heal{RESET}"
    )

    print("-" * 55)


#######################################################
# ORIGINAL WIZARD REROLL SYSTEM
#######################################################

def wizard_reroll(player_name: str) -> dict[str, int]:

    """
    Allow players to accept or reroll their starting stats.
    Each reroll consumes one remaining letter.
    """

    letters_remaining = len(player_name)

    stats = randomize_stats()

    while True:

        display_stats(stats)

        print(
            f"\nLetters remaining: {letters_remaining}"
        )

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
    Allow the player to select one starting element.
    Almighty must be purchased later in the store.
    """

    available_elements = [
        element
        for element in ELEMENTS
        if element != "Almighty"
    ]

    print()
    print(f"{PURPLE}{'=' * 55}{RESET}")

    print(
        f"{PURPLE}"
        f"{'AWAKEN YOUR ELEMENTAL POWER'.center(55)}"
        f"{RESET}"
    )

    print(f"{PURPLE}{'=' * 55}{RESET}")

    print("\nThe wizard studies you carefully.")

    print(
        '"I sense a hidden power within your soul..."'
    )

    print(
        '"Choose the element that will guide your journey."'
    )

    print()

    for index, element in enumerate(
        available_elements,
        start=1
    ):

        power = ELEMENT_POWER[element]

        mp_cost = ELEMENT_MP_COSTS[element]

        status, chance = ELEMENT_EFFECTS[element]

        color = ELEMENT_COLORS[element]

        print(
            f"{color}[{index}] {element} "
            f"| Power: {power} "
            f"| MP Cost: {mp_cost}{RESET}"
        )

        print(
            f"    Status Effect: "
            f"{status} ({chance}% chance)"
        )

        print()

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

    return selected_element


#######################################################
# COMBAT TUTORIAL
#######################################################

def display_combat_tutorial(player):

    print()
    print(f"{CYAN}{'=' * 55}{RESET}")

    print(
        f"{CYAN}"
        f"{'ADVENTURER COMBAT GUIDE'.center(55)}"
        f"{RESET}"
    )

    print(f"{CYAN}{'=' * 55}{RESET}")

    print()

    print(f"{YELLOW}PHYSICAL COMBAT{RESET}")

    print("- Uses Rock, Paper, Scissors.")
    print("- Does not consume MP.")
    print("- Winning a round restores 3 MP.")

    print()

    print(f"{PURPLE}ELEMENTAL COMBAT{RESET}")

    print("- Elemental attacks consume MP.")
    print("- Exploiting weaknesses deals double damage.")
    print("- Resistant enemies take half damage.")
    print("- Some enemies nullify or reflect attacks.")
    print("- Almighty bypasses elemental defenses.")

    print()

    print(f"{GREEN}HEALING MAGIC{RESET}")

    heal = HEALING_SPELLS["Heal"]

    print(
        f"- You begin with the Heal spell."
    )

    print(
        f"- Restores {heal['healing']} HP "
        f"for {heal['mp_cost']} MP."
    )

    print("- Additional spells unlock as you level up.")
    print("- Recovery items can be purchased at the store.")

    print()

    print(f"{BLUE}LEVELING AND RECOVERY{RESET}")

    print("- Defeat enemies to earn gold and XP.")
    print("- Leveling up increases your combat statistics.")
    print("- Leveling up fully restores HP and MP.")
    print("- The inn provides paid recovery services.")
    print("- Inn prices increase with your level.")

    print()

    print(f"{RED}GAMBLING AND DEBT{RESET}")

    print(
        "- A gambler may challenge you after a victory."
    )

    print(
        "- Gambling is optional but can increase your gold."
    )

    print(
        "- Losing can place you in debt."
    )

    print(
        "- Players without enough gold cannot pay "
        "for inn services."
    )

    print()

    print(f"{CYAN}TOWN SERVICES{RESET}")

    print("- I: Use recovery items.")
    print("- M: Cast healing magic.")
    print("- S: View full character statistics.")
    print("- Q: View main quest progress.")

    print()

    input("Press Enter to continue...")


#######################################################
# FINAL CHARACTER DISPLAY
#######################################################

def display_created_character(player):

    print()
    print(f"{GREEN}{'=' * 55}{RESET}")

    print(
        f"{GREEN}"
        f"{'CHARACTER CREATION COMPLETE'.center(55)}"
        f"{RESET}"
    )

    print(f"{GREEN}{'=' * 55}{RESET}")

    print()

    print(f"Name: {player.name}")

    print(
        f"{PURPLE}Level: {player.level}{RESET}"
    )

    print(
        f"{PURPLE}XP: {player.xp}{RESET}"
    )

    print(
        f"{YELLOW}Gold: {player.money}{RESET}"
    )

    health_bar = "#" * 25

    print(
        f"HP: {GREEN}[{health_bar}]{RESET} "
        f"{player.health}/{player.max_health}"
    )

    display_mana_bar(player)

    print(
        f"Physical Damage: "
        f"{player.min_damage}-{player.max_damage}"
    )

    print()

    print(f"{PURPLE}STARTING ELEMENT{RESET}")

    for element in player.skills:

        color = ELEMENT_COLORS[element]

        print(f"{color}- {element}{RESET}")

    print()

    print(f"{GREEN}STARTING HEALING MAGIC{RESET}")

    for spell in player.healing_spells:

        print(f"{GREEN}- {spell}{RESET}")

    print()

    print(
        '"Your journey begins now, adventurer."'
    )

    input("\nPress Enter to enter the town...")


#######################################################
# CHARACTER CREATION
#######################################################

def initialize_player() -> Player:

    """
    Create a player with randomized starting statistics,
    one elemental skill, and the basic Heal spell.
    """

    display_introduction()

    player_name = input(GREETING_MESSAGE)

    is_name_valid = check_name_validity(player_name)

    while not is_name_valid:

        player_name = input(GREETING_REPEAT)

        is_name_valid = check_name_validity(
            player_name
        )

    # Generate and accept starting statistics.
    stats = wizard_reroll(player_name)

    # Create the player.
    player = Player(
        name=player_name,
        money=stats["money"],
        max_health=stats["health"],
        min_damage=stats["min_damage"],
        max_damage=stats["max_damage"]
    )

    # Select the player's starting element.
    starting_element = choose_starting_element()

    player.skills = [starting_element]

    # Heal is already granted by the Player class.
    player.learn_healing_spell("Heal")

    # Introduce the expanded gameplay mechanics.
    display_combat_tutorial(player)

    # Display the finished character.
    display_created_character(player)

    return player