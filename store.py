import random

from game_utils import Player

from elements import (
    ELEMENT_POWER,
    ELEMENT_EFFECTS
)

from constants import (
    ROCK_PRICE,
    ROCK_MIN_DAMAGE_BONUS,
    PAPER_PRICE,
    PAPER_MAX_HEALTH_BONUS,
    SCISSORS_PRICE,
    SCISSORS_MAX_DAMAGE_BONUS,
    CROWN_PRICE,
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


#######################################################
# SHOP PRICES AND ITEMS
#######################################################

SKILL_PRICES = {
    "Fire": 6,
    "Ice": 6,
    "Lightning": 6,
    "Wind": 6,
    "Earth": 8,
    "Light": 8,
    "Dark": 8,
    "Almighty": 25
}


CONSUMABLES = {
    "Health Potion": {
        "price": 3,
        "description": "Restores 10 HP"
    },
    "Antidote": {
        "price": 2,
        "description": "Cures all status ailments"
    },
    "Fire Bomb": {
        "price": 4,
        "description": "Deals 12 base Fire damage"
    },
    "Ice Bomb": {
        "price": 4,
        "description": "Deals 12 base Ice damage"
    },
    "Thunder Bomb": {
        "price": 4,
        "description": "Deals 12 base Lightning damage"
    },
    "Sleep Powder": {
        "price": 5,
        "description": "Inflicts Sleep"
    },
    "Confusion Powder": {
        "price": 5,
        "description": "Inflicts Confusion"
    }
}


PROTECTIVE_EQUIPMENT = {
    "Flame Guard": {
        "price": 8,
        "affinities": {"Fire": "resist"}
    },
    "Frost Guard": {
        "price": 8,
        "affinities": {"Ice": "resist"}
    },
    "Thunder Guard": {
        "price": 8,
        "affinities": {"Lightning": "resist"}
    },
    "Wind Guard": {
        "price": 8,
        "affinities": {"Wind": "resist"}
    },
    "Earth Guard": {
        "price": 8,
        "affinities": {"Earth": "resist"}
    },
    "Holy Charm": {
        "price": 12,
        "affinities": {"Dark": "null"}
    },
    "Shadow Charm": {
        "price": 12,
        "affinities": {"Light": "null"}
    },
    "Mirror Shield": {
        "price": 20,
        "affinities": {
            "Fire": "reflect",
            "Ice": "reflect"
        }
    }
}


# Prevent weaker equipment from replacing stronger affinities.
AFFINITY_RANK = {
    "weak": 0,
    "normal": 1,
    "resist": 2,
    "null": 3,
    "reflect": 4
}


#######################################################
# SHOP HELPERS
#######################################################

def shop_header(title, player):

    print()
    print(f"{YELLOW}{'=' * 55}{RESET}")
    print(f"{YELLOW}{title.center(55)}{RESET}")
    print(f"{YELLOW}{'=' * 55}{RESET}")

    print(f"Available Gold: {YELLOW}{player.money}{RESET}")

    if player.money < 0:
        print(
            f"{RED}You are currently "
            f"{abs(player.money)} gold in debt!{RESET}"
        )

    print()


def get_menu_choice(max_choice):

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


def insufficient_gold():

    print(
        f"{RED}You do not have enough gold!{RESET}"
    )


def purchase_success(item, price):

    print(
        f"{GREEN}Successfully purchased "
        f"{item}!{RESET}"
    )

    print(f"{YELLOW}Gold spent: {price}{RESET}")


#######################################################
# ORIGINAL EQUIPMENT
#######################################################

def original_equipment_shop(player):

    while True:

        shop_header(
            "LEGENDARY EQUIPMENT",
            player
        )

        print(
            f"[1] Weighted Rock - "
            f"{ROCK_PRICE} gold"
        )

        print(
            f"[2] Paper Armor - "
            f"{PAPER_PRICE} gold"
        )

        print(
            f"[3] Sharpened Scissors - "
            f"{SCISSORS_PRICE} gold"
        )

        print(
            f"{YELLOW}[4] Crown of the Three Hands - "
            f"{CROWN_PRICE} gold{RESET}"
        )

        print("[0] Return to main shop")

        choice = get_menu_choice(4)

        if choice == 0:
            return

        # Weighted Rock.
        elif choice == 1:

            if player.has_weighted_rock:

                print("You already own a Weighted Rock!")

            elif player.money >= ROCK_PRICE:

                player.pay_gold(ROCK_PRICE)

                player.has_weighted_rock = True

                player.update_min_dmg(
                    ROCK_MIN_DAMAGE_BONUS
                )

                purchase_success(
                    "Weighted Rock",
                    ROCK_PRICE
                )

                print(
                    f"Minimum damage: "
                    f"{player.min_damage}"
                )

            else:
                insufficient_gold()

        # Paper Armor.
        elif choice == 2:

            if player.has_paper_armor:

                print("You already own Paper Armor!")

            elif player.money >= PAPER_PRICE:

                player.pay_gold(PAPER_PRICE)

                player.has_paper_armor = True

                player.update_max_health(
                    PAPER_MAX_HEALTH_BONUS
                )

                purchase_success(
                    "Paper Armor",
                    PAPER_PRICE
                )

                print(
                    f"Maximum health: "
                    f"{player.max_health}"
                )

            else:
                insufficient_gold()

        # Sharpened Scissors.
        elif choice == 3:

            if player.has_sharpened_scissors:

                print(
                    "You already own Sharpened Scissors!"
                )

            elif player.money >= SCISSORS_PRICE:

                player.pay_gold(SCISSORS_PRICE)

                player.has_sharpened_scissors = True

                player.update_max_dmg(
                    SCISSORS_MAX_DAMAGE_BONUS
                )

                purchase_success(
                    "Sharpened Scissors",
                    SCISSORS_PRICE
                )

                print(
                    f"Maximum damage: "
                    f"{player.max_damage}"
                )

            else:
                insufficient_gold()

        # Crown of the Three Hands.
        elif choice == 4:

            if player.has_crown:

                print("You already own the Crown!")
                return

            elif player.money >= CROWN_PRICE:

                player.pay_gold(CROWN_PRICE)

                player.has_crown = True

                purchase_success(
                    "Crown of the Three Hands",
                    CROWN_PRICE
                )

                print(
                    "You now possess the legendary "
                    "Crown of the Three Hands!"
                )

                return

            else:
                insufficient_gold()

        input("\nPress Enter to continue...")


#######################################################
# ELEMENTAL SKILL SHOP
#######################################################

def elemental_skill_shop(player):

    skills = list(SKILL_PRICES)

    while True:

        shop_header(
            "ELEMENTAL SKILL SCROLLS",
            player
        )

        for index, skill in enumerate(
            skills,
            start=1
        ):

            price = SKILL_PRICES[skill]
            power = ELEMENT_POWER[skill]

            status, chance = ELEMENT_EFFECTS[skill]

            color = ELEMENT_COLORS[skill]

            if skill in player.skills:

                ownership = " [LEARNED]"

            else:

                ownership = ""

            if skill == "Almighty":

                description = "Bypasses all affinities"

            else:

                description = f"{status}: {chance}%"

            print(
                f"{color}[{index}] {skill} "
                f"- {price} gold "
                f"| Power: {power} "
                f"| {description}"
                f"{ownership}{RESET}"
            )

        print("[0] Return to main shop")

        choice = get_menu_choice(len(skills))

        if choice == 0:
            return

        skill = skills[choice - 1]

        price = SKILL_PRICES[skill]

        # Prevent duplicate purchases.
        if skill in player.skills:

            print(
                f"{RED}You already know "
                f"{skill}!{RESET}"
            )

        elif player.money >= price:

            player.pay_gold(price)

            player.learn_skill(skill)

            purchase_success(skill, price)

            print(
                f"{ELEMENT_COLORS[skill]}"
                f"You learned {skill}!{RESET}"
            )

        else:
            insufficient_gold()

        input("\nPress Enter to continue...")


#######################################################
# CONSUMABLE ITEM SHOP
#######################################################

def consumable_shop(player):

    items = list(CONSUMABLES)

    while True:

        shop_header(
            "POTIONS AND COMBAT ITEMS",
            player
        )

        for index, item in enumerate(
            items,
            start=1
        ):

            price = CONSUMABLES[item]["price"]

            description = (
                CONSUMABLES[item]["description"]
            )

            owned = player.items.get(item, 0)

            print(
                f"[{index}] {item} "
                f"- {price} gold "
                f"| {description} "
                f"| Owned: {owned}"
            )

        print("[0] Return to main shop")

        choice = get_menu_choice(len(items))

        if choice == 0:
            return

        item = items[choice - 1]

        price = CONSUMABLES[item]["price"]

        if player.money >= price:

            player.pay_gold(price)

            player.add_item(item)

            purchase_success(item, price)

            print(
                f"You now own "
                f"{player.items[item]} {item}(s)."
            )

        else:
            insufficient_gold()

        input("\nPress Enter to continue...")


#######################################################
# ELEMENTAL PROTECTION SHOP
#######################################################

def protective_equipment_shop(player):

    equipment_list = list(PROTECTIVE_EQUIPMENT)

    while True:

        shop_header(
            "ELEMENTAL PROTECTION",
            player
        )

        for index, equipment in enumerate(
            equipment_list,
            start=1
        ):

            data = PROTECTIVE_EQUIPMENT[equipment]

            price = data["price"]

            descriptions = []

            for element, affinity in (
                data["affinities"].items()
            ):

                descriptions.append(
                    f"{element}: {affinity.upper()}"
                )

            description = ", ".join(descriptions)

            if equipment in player.equipment:

                ownership = " [OWNED]"

            else:

                ownership = ""

            print(
                f"[{index}] {equipment} "
                f"- {price} gold "
                f"| {description}"
                f"{ownership}"
            )

        print("[0] Return to main shop")

        choice = get_menu_choice(
            len(equipment_list)
        )

        if choice == 0:
            return

        equipment = equipment_list[choice - 1]

        data = PROTECTIVE_EQUIPMENT[equipment]

        price = data["price"]

        if equipment in player.equipment:

            print(
                f"{RED}You already own "
                f"{equipment}!{RESET}"
            )

        elif player.money >= price:

            player.pay_gold(price)

            player.add_equipment(equipment)

            # Apply the equipment's elemental protection.
            for element, affinity in (
                data["affinities"].items()
            ):

                current_affinity = (
                    player.affinities.get(
                        element,
                        "normal"
                    )
                )

                # Only apply stronger elemental protection.
                if (
                    AFFINITY_RANK[affinity]
                    > AFFINITY_RANK[current_affinity]
                ):

                    player.set_affinity(
                        element,
                        affinity
                    )

                print(
                    f"{CYAN}{element} affinity: "
                    f"{player.affinities[element].upper()}"
                    f"{RESET}"
                )

            purchase_success(equipment, price)

        else:
            insufficient_gold()

        input("\nPress Enter to continue...")


#######################################################
# MAIN SHOP
#######################################################

def shop(player: Player):

    while not player.has_crown:

        shop_header(
            "ROCK, PAPER, SCISSORS EMPORIUM",
            player
        )

        print(
            '"Welcome, traveler! '
            'What can I offer you today?"'
        )

        print()

        print("[1] Original Equipment and Crown")

        print(
            f"{PURPLE}[2] Elemental Skill Scrolls{RESET}"
        )

        print(
            f"{GREEN}[3] Potions and Combat Items{RESET}"
        )

        print(
            f"{CYAN}[4] Elemental Protection{RESET}"
        )

        print("[0] Leave the shop")

        choice = get_menu_choice(4)

        if choice == 1:

            original_equipment_shop(player)

        elif choice == 2:

            elemental_skill_shop(player)

        elif choice == 3:

            consumable_shop(player)

        elif choice == 4:

            protective_equipment_shop(player)

        elif choice == 0:

            print("You leave the shop.")

            return