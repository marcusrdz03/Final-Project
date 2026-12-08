# ============================================================
# STUDENT IMPLEMENTATION FILE
# ============================================================

from text import (
    MAIN_SCREEN,
    VALID_MAIN_CHOICES,
    MAIN_REPEAT_MESSAGE
)

from game_utils import Player

from elements import (
    ELEMENT_POWER,
    ELEMENT_EFFECTS
)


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

AFFINITY_COLORS = {
    "weak": RED,
    "normal": WHITE,
    "resist": GREEN,
    "null": CYAN,
    "reflect": PURPLE
}


#######################################################
# HEALTH BAR
#######################################################

def display_health_bar(player):

    bar_length = 25

    current_health = max(0, player.health)

    health_ratio = current_health / player.max_health

    filled = min(
        bar_length,
        int(health_ratio * bar_length)
    )

    empty = bar_length - filled

    if health_ratio > 0.5:
        color = GREEN

    elif health_ratio > 0.25:
        color = YELLOW

    else:
        color = RED

    bar = "#" * filled + "-" * empty

    print(
        f"Health: {color}[{bar}]{RESET} "
        f"{current_health}/{player.max_health} HP"
    )


#######################################################
# CHARACTER STATISTICS
#######################################################

def display_stats(player: Player):
    """
    Display the player's statistics, learned elements,
    inventory, protective equipment, affinities,
    and active status ailments.

    Displaying information does not change player attributes.
    """

    print()
    print(f"{CYAN}{'=' * 55}{RESET}")
    print(f"{CYAN}{'CHARACTER STATUS'.center(55)}{RESET}")
    print(f"{CYAN}{'=' * 55}{RESET}")

    print(f"Name: {player.name}")

    # Display gold or debt.
    if player.money < 0:

        print(
            f"Money: {RED}{player.money} gold{RESET}"
        )

        print(
            f"{RED}Outstanding Debt: "
            f"{abs(player.money)} gold{RESET}"
        )

    else:

        print(
            f"Money: {YELLOW}{player.money} gold{RESET}"
        )

    display_health_bar(player)

    print(f"Minimum Damage: {player.min_damage}")
    print(f"Maximum Damage: {player.max_damage}")


    ###################################################
    # LEARNED ELEMENTS
    ###################################################

    print()
    print(f"{PURPLE}LEARNED ELEMENTS{RESET}")
    print("-" * 55)

    if player.skills:

        for skill in player.skills:

            color = ELEMENT_COLORS.get(skill, WHITE)

            power = ELEMENT_POWER[skill]

            status, chance = ELEMENT_EFFECTS[skill]

            if skill == "Almighty":

                description = "Bypasses all affinities"

            else:

                description = f"{status}: {chance}%"

            print(
                f"{color}- {skill} "
                f"| Power: {power} "
                f"| {description}{RESET}"
            )

    else:

        print("No elemental skills learned.")


    ###################################################
    # ORIGINAL EQUIPMENT AND INVENTORY
    ###################################################

    owned_items = []

    if player.has_weighted_rock:

        owned_items.append("Weighted Rock")

    if player.has_paper_armor:

        owned_items.append("Paper Armor")

    if player.has_sharpened_scissors:

        owned_items.append("Sharpened Scissors")

    if player.has_crown:

        owned_items.append("Crown of the Three Hands")

    if owned_items:

        print()
        print(f"{YELLOW}INVENTORY{RESET}")
        print("-" * 55)

        for item in owned_items:

            print(f"- {item}")


    ###################################################
    # CONSUMABLE ITEMS
    ###################################################

    print()
    print(f"{GREEN}CONSUMABLE ITEMS{RESET}")
    print("-" * 55)

    has_consumables = False

    for item, quantity in player.items.items():

        if quantity > 0:

            print(f"- {item} x{quantity}")

            has_consumables = True

    if not has_consumables:

        print("No consumable items owned.")


    ###################################################
    # PROTECTIVE EQUIPMENT
    ###################################################

    print()
    print(f"{CYAN}PROTECTIVE EQUIPMENT{RESET}")
    print("-" * 55)

    if player.equipment:

        for equipment in player.equipment:

            print(f"- {equipment}")

    else:

        print("No protective equipment owned.")


    ###################################################
    # ELEMENTAL AFFINITIES
    ###################################################

    print()
    print(f"{BLUE}ELEMENTAL AFFINITIES{RESET}")
    print("-" * 55)

    for element, affinity in player.affinities.items():

        if element == "Almighty":
            continue

        element_color = ELEMENT_COLORS.get(
            element,
            WHITE
        )

        affinity_color = AFFINITY_COLORS.get(
            affinity,
            WHITE
        )

        print(
            f"{element_color}{element:<12}{RESET}"
            f"{affinity_color}"
            f"{affinity.upper()}{RESET}"
        )

    print("Almighty    Cannot be defended against")


    ###################################################
    # ACTIVE STATUS AILMENTS
    ###################################################

    print()
    print(f"{RED}STATUS AILMENTS{RESET}")
    print("-" * 55)

    if player.status_effects:

        for status, turns in (
            player.status_effects.items()
        ):

            print(
                f"{RED}- {status} "
                f"({turns} turn(s) remaining){RESET}"
            )

    else:

        print(f"{GREEN}No active ailments.{RESET}")

    print()
    print(f"{CYAN}{'=' * 55}{RESET}")

    input("\nPress Enter to continue...")


#######################################################
# MAIN TOWN MENU
#######################################################

def chose_what_to_do(player: Player) -> str:
    """
    Display the player's statistics and the town menu.
    Validate the player's choice and return it to game.py.
    """

    display_stats(player)

    print()
    print(f"{YELLOW}{'=' * 55}{RESET}")
    print(f"{YELLOW}{'ADVENTURER TOWN'.center(55)}{RESET}")
    print(f"{YELLOW}{'=' * 55}{RESET}")

    print(r"""
             /\             /\
            /  \           /  \
           /____\         /____\
           | [] |         | [] |
           |    |   ___   |    |
           | __ |  |   |  | __ |
        ___||__||__|___|__||__||___
    """)

    main_message = MAIN_SCREEN.replace(
        "~PLAYERNAME~",
        player.name
    )

    game_state = input(main_message)

    while game_state not in VALID_MAIN_CHOICES:

        game_state = input(MAIN_REPEAT_MESSAGE)

    return game_state