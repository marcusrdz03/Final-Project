from game_utils import Player
from ailments import cure_all_statuses

from healing import (
    restore_health,
    restore_mana,
    display_mana_bar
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


#######################################################
# LEVEL-BASED INN PRICING
#######################################################

INN_PRICES = {
    "early": {
        "standard": 3,
        "purification": 2,
        "deluxe": 4
    },

    "mid": {
        "standard": 5,
        "purification": 3,
        "deluxe": 7
    },

    "late": {
        "standard": 7,
        "purification": 4,
        "deluxe": 10
    },

    "max": {
        "standard": 10,
        "purification": 5,
        "deluxe": 14
    }
}


def get_inn_prices(player):

    if player.level <= 3:

        return INN_PRICES["early"]

    elif player.level <= 6:

        return INN_PRICES["mid"]

    elif player.level <= 9:

        return INN_PRICES["late"]

    else:

        return INN_PRICES["max"]


#######################################################
# INN DISPLAY
#######################################################

def display_inn(player):

    prices = get_inn_prices(player)

    print()
    print(f"{YELLOW}{'=' * 55}{RESET}")
    print(f"{YELLOW}{'THE TRAVELER INN'.center(55)}{RESET}")
    print(f"{YELLOW}{'=' * 55}{RESET}")

    print(YELLOW)

    print(r"""
                 (  )
                  ||
                 _||_
                /    \
               /______\
              /________\
              | []  [] |
              |   __   |
          ____|__|  |__|____
         /__________________\
    """)

    print(RESET)

    print('"Welcome, weary traveler."')
    print('"Rest your body and restore your magic."')

    print()

    print(f"Name: {player.name}")
    print(f"Level: {player.level}")

    ###################################################
    # GOLD AND DEBT
    ###################################################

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

    ###################################################
    # HEALTH BAR
    ###################################################

    bar_length = 25

    health_ratio = player.health / player.max_health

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
        f"{player.health}/{player.max_health}"
    )

    ###################################################
    # MANA BAR
    ###################################################

    display_mana_bar(player)

    ###################################################
    # STATUS AILMENTS
    ###################################################

    print()

    if player.status_effects:

        print(f"{RED}Active Status Ailments:{RESET}")

        for status, turns in player.status_effects.items():

            print(f"- {status}: {turns} turn(s)")

    else:

        print(f"{GREEN}No active ailments.{RESET}")

    ###################################################
    # RECOVERY MENU
    ###################################################

    print()
    print(f"{CYAN}RECOVERY SERVICES{RESET}")
    print("-" * 55)

    print(
        f"{YELLOW}[1] Standard Rest - "
        f"{prices['standard']} gold{RESET}"
    )

    print("    Fully restores HP and MP.")

    print()

    print(
        f"{CYAN}[2] Purification - "
        f"{prices['purification']} gold{RESET}"
    )

    print("    Removes all status ailments.")

    print()

    print(
        f"{PURPLE}[3] Deluxe Rest - "
        f"{prices['deluxe']} gold{RESET}"
    )

    print("    Fully restores HP and MP.")
    print("    Removes all status ailments.")

    # Display the savings offered by Deluxe Rest.
    savings = (
        prices["standard"]
        + prices["purification"]
        - prices["deluxe"]
    )

    if savings > 0:

        print(
            f"    {GREEN}Save {savings} gold "
            f"with this package!{RESET}"
        )

    print()
    print("[0] Return to town")

    print("-" * 55)

    print(
        f"{CYAN}Inn prices scale with "
        f"your character level.{RESET}"
    )


#######################################################
# STANDARD REST
#######################################################

def standard_rest(player):

    price = get_inn_prices(player)["standard"]

    if player.money < price:

        print(
            f"{RED}You cannot afford "
            f"a standard room!{RESET}"
        )

        print(f"Required Gold: {price}")

        return False

    player.pay_gold(price)

    print()
    print(f"{GREEN}STANDARD REST COMPLETE!{RESET}")

    print("You stay the night at the inn.")

    restore_health(
        player,
        player.max_health
    )

    restore_mana(
        player,
        player.max_mana
    )

    print(
        f"{GREEN}Your health is fully restored!{RESET}"
    )

    print(
        f"{BLUE}Your mana is fully restored!{RESET}"
    )

    print(
        f"{YELLOW}Gold spent: {price}{RESET}"
    )

    print(f"Remaining Gold: {player.money}")

    return True


#######################################################
# PURIFICATION
#######################################################

def purification(player):

    price = get_inn_prices(player)["purification"]

    if not player.status_effects:

        print(
            f"{GREEN}You have no ailments "
            f"that need purification.{RESET}"
        )

        return False

    if player.money < price:

        print(
            f"{RED}You cannot afford "
            f"purification!{RESET}"
        )

        print(f"Required Gold: {price}")

        return False

    player.pay_gold(price)

    print()
    print(f"{CYAN}PURIFICATION COMPLETE!{RESET}")

    cure_all_statuses(player)

    print(
        f"{YELLOW}Gold spent: {price}{RESET}"
    )

    print(f"Remaining Gold: {player.money}")

    return True


#######################################################
# DELUXE REST
#######################################################

def deluxe_rest(player):

    price = get_inn_prices(player)["deluxe"]

    if player.money < price:

        print(
            f"{RED}You cannot afford "
            f"a deluxe room!{RESET}"
        )

        print(f"Required Gold: {price}")

        return False

    player.pay_gold(price)

    print()
    print(f"{PURPLE}DELUXE REST COMPLETE!{RESET}")

    print(
        "You enjoy a comfortable room "
        "and magical treatment."
    )

    restore_health(
        player,
        player.max_health
    )

    restore_mana(
        player,
        player.max_mana
    )

    if player.status_effects:

        cure_all_statuses(player)

    print(
        f"{GREEN}Your health is fully restored!{RESET}"
    )

    print(
        f"{BLUE}Your mana is fully restored!{RESET}"
    )

    print(
        f"{GREEN}You have no active ailments.{RESET}"
    )

    print(
        f"{YELLOW}Gold spent: {price}{RESET}"
    )

    print(f"Remaining Gold: {player.money}")

    return True


#######################################################
# MAIN INN FUNCTION
#######################################################

def rest(player: Player):

    """
    Allow players to purchase health, mana,
    and status recovery services.

    Prices increase as the player levels up.
    """

    while True:

        display_inn(player)

        choice = input("\nChoose a recovery service: ")

        while choice not in ["0", "1", "2", "3"]:

            choice = input(
                "Invalid choice. Please choose 0-3: "
            )

        if choice == "1":

            standard_rest(player)

        elif choice == "2":

            purification(player)

        elif choice == "3":

            deluxe_rest(player)

        elif choice == "0":

            print()
            print("You leave the inn.")
            print('"Safe travels, adventurer."')

            input("Press Enter to continue...")

            return

        input("\nPress Enter to continue...")