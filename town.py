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

from progression import display_xp_bar

from healing import (
    HEALING_ITEMS,
    HEALING_SPELLS,
    ELEMENT_MP_COSTS,
    display_mana_bar,
    use_healing_item,
    cast_healing_spell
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

    filled = max(
        0,
        min(bar_length, int(health_ratio * bar_length))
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
        f"HP: {color}[{bar}]{RESET} "
        f"{current_health}/{player.max_health}"
    )


#######################################################
# GOLD AND DEBT
#######################################################

def display_gold(player):

    if player.money < 0:

        print(
            f"{RED}Outstanding Debt: "
            f"{abs(player.money)} gold{RESET}"
        )

    else:

        print(
            f"{YELLOW}Available Gold: "
            f"{player.money}{RESET}"
        )


#######################################################
# BASIC CHARACTER INFORMATION
#######################################################

def display_basic_stats(player):

    print(f"Name: {player.name}")

    print(
        f"{PURPLE}Level: {player.level}{RESET}"
    )

    display_gold(player)

    print()

    display_health_bar(player)

    display_mana_bar(player)

    display_xp_bar(player)

    print()

    print(
        f"Physical Damage: "
        f"{player.min_damage}-{player.max_damage}"
    )

    print(
        f"Elemental Damage Bonus: "
        f"+{player.elemental_bonus}"
    )


#######################################################
# BATTLE STATISTICS
#######################################################

def display_battle_records(player):

    print()
    print(f"{CYAN}BATTLE RECORDS{RESET}")
    print("-" * 55)

    print(
        f"{GREEN}Battles Won: "
        f"{player.battles_won}{RESET}"
    )

    print(
        f"{YELLOW}Battles Escaped: "
        f"{player.battles_fled}{RESET}"
    )

    total_battles = (
        player.battles_won
        + player.battles_fled
    )

    print(f"Recorded Encounters: {total_battles}")

    if total_battles > 0:

        win_rate = (
            player.battles_won
            / total_battles
            * 100
        )

        print(f"Victory Rate: {win_rate:.1f}%")

    else:

        print("Victory Rate: N/A")


#######################################################
# ELEMENTAL SKILLS
#######################################################

def display_elemental_skills(player):

    print()
    print(f"{PURPLE}LEARNED ELEMENTS{RESET}")
    print("-" * 55)

    if not player.skills:

        print("No elemental skills learned.")

        return

    for skill in player.skills:

        color = ELEMENT_COLORS.get(
            skill,
            WHITE
        )

        power = (
            ELEMENT_POWER[skill]
            + player.elemental_bonus
        )

        mp_cost = ELEMENT_MP_COSTS[skill]

        status, chance = ELEMENT_EFFECTS[skill]

        if skill == "Almighty":

            description = "Bypasses all affinities"

        else:

            description = f"{status}: {chance}%"

        print(
            f"{color}- {skill} "
            f"| Power: {power} "
            f"| {mp_cost} MP{RESET}"
        )

        print(f"    {description}")


#######################################################
# HEALING SPELL INFORMATION
#######################################################

def display_healing_spells(player):

    print()
    print(f"{GREEN}HEALING AND SUPPORT SPELLS{RESET}")
    print("-" * 55)

    if not player.healing_spells:

        print("No healing spells learned.")

        return

    for spell in player.healing_spells:

        data = HEALING_SPELLS[spell]

        print(
            f"{GREEN}- {spell} "
            f"| {data['mp_cost']} MP{RESET}"
        )

        print(
            f"    {data['description']}"
        )


#######################################################
# EQUIPMENT INFORMATION
#######################################################

def display_equipment(player):

    print()
    print(f"{YELLOW}ORIGINAL EQUIPMENT{RESET}")
    print("-" * 55)

    owned_items = []

    if player.has_weighted_rock:

        owned_items.append("Weighted Rock")

    if player.has_paper_armor:

        owned_items.append("Paper Armor")

    if player.has_sharpened_scissors:

        owned_items.append("Sharpened Scissors")

    if player.has_crown:

        owned_items.append(
            "Crown of the Three Hands"
        )

    if owned_items:

        for item in owned_items:

            print(f"- {item}")

    else:

        print("No original equipment owned.")

    print()
    print(f"{CYAN}PROTECTIVE EQUIPMENT{RESET}")
    print("-" * 55)

    if player.equipment:

        for equipment in player.equipment:

            print(f"- {equipment}")

    else:

        print("No protective equipment owned.")


#######################################################
# CONSUMABLE INVENTORY
#######################################################

def display_inventory(player):

    print()
    print(f"{GREEN}CONSUMABLE INVENTORY{RESET}")
    print("-" * 55)

    has_items = False

    for item, quantity in player.items.items():

        if quantity <= 0:

            continue

        has_items = True

        if item in HEALING_ITEMS:

            data = HEALING_ITEMS[item]

            if data.get("mp") or data.get("full_mp"):

                color = BLUE

            elif data.get("hp") or data.get("full_hp"):

                color = GREEN

            else:

                color = CYAN

            print(
                f"{color}- {item} "
                f"x{quantity}{RESET}"
            )

            print(
                f"    {data['description']}"
            )

        else:

            print(
                f"{YELLOW}- {item} "
                f"x{quantity}{RESET}"
            )

            print("    Combat item")

    if not has_items:

        print("No consumable items owned.")


#######################################################
# ELEMENTAL AFFINITIES
#######################################################

def display_affinities(player):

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

    print(
        "Almighty    Cannot be defended against"
    )


#######################################################
# STATUS AILMENTS
#######################################################

def display_ailments(player):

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

        print(
            f"{GREEN}No active ailments.{RESET}"
        )


#######################################################
# QUEST PROGRESSION
#######################################################

def display_quest(player):

    print()
    print(f"{YELLOW}{'=' * 55}{RESET}")

    print(
        f"{YELLOW}"
        f"{'MAIN QUEST: THE THREE HANDS'.center(55)}"
        f"{RESET}"
    )

    print(f"{YELLOW}{'=' * 55}{RESET}")

    # Level requirement.
    if player.level >= 7:

        print(
            f"{GREEN}[COMPLETE] "
            f"Reach Level 7{RESET}"
        )

    else:

        print(
            f"{RED}[IN PROGRESS] "
            f"Reach Level 7 "
            f"({player.level}/7){RESET}"
        )

    # Final boss requirement.
    if player.defeated_abyssal_king:

        print(
            f"{GREEN}[COMPLETE] "
            f"Defeat the Abyssal King{RESET}"
        )

    elif player.level < 7:

        print(
            f"{GRAY}[LOCKED] "
            f"Defeat the Abyssal King{RESET}"
        )

        print(
            "    Boss encounters unlock at Level 7."
        )

    else:

        print(
            f"{RED}[IN PROGRESS] "
            f"Defeat the Abyssal King{RESET}"
        )

        print(
            "    The Abyssal King may appear "
            "on the battlefield."
        )

    # Gold requirement.
    if player.money >= 75 or player.has_crown:

        print(
            f"{GREEN}[COMPLETE] "
            f"Obtain 75 gold{RESET}"
        )

    else:

        print(
            f"{RED}[IN PROGRESS] "
            f"Obtain 75 gold "
            f"({player.money}/75){RESET}"
        )

        remaining = 75 - player.money

        print(
            f"    Gold still needed: {remaining}"
        )

    # Crown requirement.
    if player.has_crown:

        print(
            f"{GREEN}[COMPLETE] "
            f"Purchase the Crown{RESET}"
        )

    elif player.can_purchase_crown():

        print(
            f"{YELLOW}[AVAILABLE] "
            f"Purchase the Crown{RESET}"
        )

        print(
            "    Visit the store to finish "
            "your adventure!"
        )

    else:

        print(
            f"{GRAY}[LOCKED] "
            f"Purchase the Crown{RESET}"
        )

    print(f"{YELLOW}{'=' * 55}{RESET}")


#######################################################
# COMPLETE CHARACTER STATISTICS
#######################################################

def display_stats(player: Player):

    """
    Display character statistics without
    modifying player attributes.
    """

    print()
    print(f"{CYAN}{'=' * 55}{RESET}")

    print(
        f"{CYAN}"
        f"{'CHARACTER STATUS'.center(55)}"
        f"{RESET}"
    )

    print(f"{CYAN}{'=' * 55}{RESET}")

    display_basic_stats(player)

    display_battle_records(player)

    display_elemental_skills(player)

    display_healing_spells(player)

    display_equipment(player)

    display_inventory(player)

    display_affinities(player)

    display_ailments(player)

    display_quest(player)

    input("\nPress Enter to continue...")


#######################################################
# MENU INPUT HELPER
#######################################################

def get_town_menu_choice(max_choice):

    valid_choices = [
        str(number)
        for number in range(max_choice + 1)
    ]

    choice = input("\nYour choice: ")

    while choice not in valid_choices:

        choice = input(
            "Invalid choice. Please try again: "
        )

    return int(choice)


#######################################################
# OUT-OF-COMBAT ITEM USAGE
#######################################################

def inventory_menu(player):

    while True:

        print()
        print(f"{GREEN}{'=' * 55}{RESET}")

        print(
            f"{GREEN}"
            f"{'RECOVERY INVENTORY'.center(55)}"
            f"{RESET}"
        )

        print(f"{GREEN}{'=' * 55}{RESET}")

        display_health_bar(player)

        display_mana_bar(player)

        display_gold(player)

        display_ailments(player)

        available_items = []

        for item, quantity in player.items.items():

            if quantity > 0 and item in HEALING_ITEMS:

                available_items.append(item)

        if not available_items:

            print()
            print("You have no usable recovery items.")

            input("Press Enter to return to town...")

            return

        print()

        for index, item in enumerate(
            available_items,
            start=1
        ):

            data = HEALING_ITEMS[item]

            print(
                f"{GREEN}[{index}] {item} "
                f"x{player.items[item]}{RESET}"
            )

            print(
                f"    {data['description']}"
            )

        print("[0] Return to town")

        choice = get_town_menu_choice(
            len(available_items)
        )

        if choice == 0:

            return

        item = available_items[choice - 1]

        use_healing_item(player, item)

        input("\nPress Enter to continue...")


#######################################################
# OUT-OF-COMBAT HEALING MAGIC
#######################################################

def town_healing_menu(player):

    # Regeneration requires combat turns.
    spells = [
        spell
        for spell in player.healing_spells
        if spell != "Regeneration"
    ]

    while True:

        print()
        print(f"{GREEN}{'=' * 55}{RESET}")

        print(
            f"{GREEN}"
            f"{'RECOVERY MAGIC'.center(55)}"
            f"{RESET}"
        )

        print(f"{GREEN}{'=' * 55}{RESET}")

        display_health_bar(player)

        display_mana_bar(player)

        display_ailments(player)

        if not spells:

            print("No usable healing spells learned.")

            input("Press Enter to return to town...")

            return

        print()

        for index, spell in enumerate(
            spells,
            start=1
        ):

            data = HEALING_SPELLS[spell]

            cost = data["mp_cost"]

            if player.mana >= cost:

                color = GREEN

            else:

                color = GRAY

            print(
                f"{color}[{index}] {spell} "
                f"| {cost} MP{RESET}"
            )

            print(
                f"    {data['description']}"
            )

        print("[0] Return to town")

        choice = get_town_menu_choice(
            len(spells)
        )

        if choice == 0:

            return

        spell = spells[choice - 1]

        cast_healing_spell(player, spell)

        input("\nPress Enter to continue...")


#######################################################
# TOWN ARTWORK
#######################################################

def display_town_art():

    print(YELLOW)

    print(r"""
             /\             /\
            /  \           /  \
           /____\         /____\
           | [] |         | [] |
           |    |   ___   |    |
           | __ |  |   |  | __ |
        ___||__||__|___|__||__||___

             ADVENTURER TOWN
    """)

    print(RESET)


#######################################################
# MAIN TOWN MENU
#######################################################

def chose_what_to_do(player: Player) -> str:

    """
    Display town services and character information.

    Original game choices are returned to game.py.
    New town options are handled internally.
    """

    while True:

        print()
        print(f"{YELLOW}{'=' * 55}{RESET}")

        display_town_art()

        print(f"{YELLOW}{'=' * 55}{RESET}")

        display_basic_stats(player)

        if player.status_effects:

            display_ailments(player)

        print()

        print(
            f"{CYAN}ADDITIONAL TOWN SERVICES{RESET}"
        )

        print(
            f"{GREEN}[I] Use Recovery Items{RESET}"
        )

        print(
            f"{BLUE}[M] Cast Healing Magic{RESET}"
        )

        print(
            f"{CYAN}[S] Full Character Status{RESET}"
        )

        print(
            f"{YELLOW}[Q] Main Quest Progress{RESET}"
        )

        print()

        # Preserve the professor's original town menu.
        main_message = MAIN_SCREEN.replace(
            "~PLAYERNAME~",
            player.name
        )

        game_state = input(main_message).strip().lower()

        if game_state == "i":

            inventory_menu(player)

        elif game_state == "m":

            town_healing_menu(player)

        elif game_state == "s":

            display_stats(player)

        elif game_state == "q":

            display_quest(player)

            input("\nPress Enter to return to town...")

        elif game_state in VALID_MAIN_CHOICES:

            return game_state

        else:

            print(
                f"{RED}Invalid choice. "
                f"Please try again.{RESET}"
            )