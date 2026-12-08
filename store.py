from game_utils import Player

from elements import (
    ELEMENT_POWER,
    ELEMENT_EFFECTS
)

from healing import (
    HEALING_SPELLS,
    HEALING_ITEMS,
    ELEMENT_MP_COSTS
)

from constants import (
    ROCK_PRICE,
    ROCK_MIN_DAMAGE_BONUS,
    PAPER_PRICE,
    PAPER_MAX_HEALTH_BONUS,
    SCISSORS_PRICE,
    SCISSORS_MAX_DAMAGE_BONUS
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


#######################################################
# CROWN REQUIREMENTS
#######################################################

CROWN_PRICE = 75
CROWN_MIN_LEVEL = 7


#######################################################
# ELEMENTAL SKILL PRICES
#######################################################

SKILL_PRICES = {
    "Fire": 6,
    "Ice": 6,
    "Lightning": 7,
    "Wind": 6,
    "Earth": 9,
    "Light": 10,
    "Dark": 10,
    "Almighty": 25
}


#######################################################
# OFFENSIVE COMBAT ITEMS
#######################################################

OFFENSIVE_ITEMS = {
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


#######################################################
# ELEMENTAL PROTECTIVE EQUIPMENT
#######################################################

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
    print(f"{YELLOW}{'=' * 60}{RESET}")
    print(f"{YELLOW}{title.center(60)}{RESET}")
    print(f"{YELLOW}{'=' * 60}{RESET}")

    print(f"Adventurer: {player.name}")
    print(f"Level: {player.level}")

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

    print(
        f"{GREEN}HP: {player.health}/"
        f"{player.max_health}{RESET}"
    )

    print(
        f"{BLUE}MP: {player.mana}/"
        f"{player.max_mana}{RESET}"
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

    print(
        f"{YELLOW}Gold spent: {price}{RESET}"
    )


#######################################################
# CROWN PURCHASE REQUIREMENTS
#######################################################

def display_crown_requirements(player):

    print()
    print(f"{YELLOW}CROWN REQUIREMENTS{RESET}")

    if player.level >= CROWN_MIN_LEVEL:

        print(f"{GREEN}[COMPLETE] Reach Level 7{RESET}")

    else:

        print(
            f"{RED}[LOCKED] Reach Level 7 "
            f"(Current: {player.level}){RESET}"
        )

    if player.defeated_abyssal_king:

        print(
            f"{GREEN}[COMPLETE] Defeat "
            f"the Abyssal King{RESET}"
        )

    else:

        print(
            f"{RED}[LOCKED] Defeat "
            f"the Abyssal King{RESET}"
        )

    if player.money >= CROWN_PRICE:

        print(
            f"{GREEN}[COMPLETE] Obtain "
            f"{CROWN_PRICE} gold{RESET}"
        )

    else:

        print(
            f"{RED}[LOCKED] Obtain "
            f"{CROWN_PRICE} gold "
            f"(Current: {player.money}){RESET}"
        )


#######################################################
# PURCHASE THE CROWN
#######################################################

def purchase_crown(player):

    if player.has_crown:

        print("You already own the Crown.")

        return True

    if not player.can_purchase_crown():

        print(
            f"{RED}You have not fulfilled "
            f"the Crown's requirements!{RESET}"
        )

        display_crown_requirements(player)

        return False

    player.pay_gold(CROWN_PRICE)

    player.has_crown = True

    print(YELLOW)

    print(r"""
             *       *       *
             |\     /|\     /|
             | \___/ | \___/ |
             |               |
             |  O    O    O  |
             |_______________|
             |_______________|

          CROWN OF THE THREE HANDS
    """)

    print(RESET)

    purchase_success(
        "Crown of the Three Hands",
        CROWN_PRICE
    )

    print(
        f"{GREEN}You have completed "
        f"your legendary adventure!{RESET}"
    )

    return True


#######################################################
# ORIGINAL EQUIPMENT SHOP
#######################################################

def original_equipment_shop(player):

    while True:

        shop_header(
            "LEGENDARY EQUIPMENT",
            player
        )

        rock_owned = (
            " [OWNED]"
            if player.has_weighted_rock
            else ""
        )

        paper_owned = (
            " [OWNED]"
            if player.has_paper_armor
            else ""
        )

        scissors_owned = (
            " [OWNED]"
            if player.has_sharpened_scissors
            else ""
        )

        print(
            f"[1] Weighted Rock - "
            f"{ROCK_PRICE} gold{rock_owned}"
        )

        print(
            f"    +{ROCK_MIN_DAMAGE_BONUS} "
            f"minimum physical damage"
        )

        print(
            f"[2] Paper Armor - "
            f"{PAPER_PRICE} gold{paper_owned}"
        )

        print(
            f"    +{PAPER_MAX_HEALTH_BONUS} "
            f"maximum HP"
        )

        print(
            f"[3] Sharpened Scissors - "
            f"{SCISSORS_PRICE} gold{scissors_owned}"
        )

        print(
            f"    +{SCISSORS_MAX_DAMAGE_BONUS} "
            f"maximum physical damage"
        )

        if player.can_purchase_crown():

            crown_color = YELLOW
            crown_status = " [AVAILABLE]"

        else:

            crown_color = GRAY
            crown_status = " [LOCKED]"

        print(
            f"{crown_color}"
            f"[4] Crown of the Three Hands - "
            f"{CROWN_PRICE} gold"
            f"{crown_status}{RESET}"
        )

        display_crown_requirements(player)

        print("\n[0] Return to main shop")

        choice = get_menu_choice(4)

        if choice == 0:

            return

        ################################################
        # WEIGHTED ROCK
        ################################################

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

            else:

                insufficient_gold()

        ################################################
        # PAPER ARMOR
        ################################################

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

            else:

                insufficient_gold()

        ################################################
        # SHARPENED SCISSORS
        ################################################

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

            else:

                insufficient_gold()

        ################################################
        # CROWN
        ################################################

        elif choice == 4:

            if purchase_crown(player):

                return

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

            power = (
                ELEMENT_POWER[skill]
                + player.elemental_bonus
            )

            mp_cost = ELEMENT_MP_COSTS[skill]

            status, chance = ELEMENT_EFFECTS[skill]

            color = ELEMENT_COLORS[skill]

            if skill in player.skills:

                ownership = " [LEARNED]"

            else:

                ownership = ""

            if skill == "Almighty":

                description = (
                    "Bypasses all elemental affinities"
                )

            else:

                description = (
                    f"{status}: {chance}%"
                )

            print(
                f"{color}[{index}] {skill} "
                f"- {price} gold"
                f"{ownership}{RESET}"
            )

            print(
                f"    Power: {power} "
                f"| MP Cost: {mp_cost}"
            )

            print(f"    {description}")

        print("\n[0] Return to main shop")

        choice = get_menu_choice(len(skills))

        if choice == 0:

            return

        skill = skills[choice - 1]

        price = SKILL_PRICES[skill]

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
# HEALING SPELL SHOP
#######################################################

def healing_spell_shop(player):

    spells = list(HEALING_SPELLS)

    # Organize spells by unlock level.
    spells.sort(
        key=lambda spell:
        HEALING_SPELLS[spell]["min_level"]
    )

    while True:

        shop_header(
            "HEALING AND SUPPORT MAGIC",
            player
        )

        for index, spell in enumerate(
            spells,
            start=1
        ):

            data = HEALING_SPELLS[spell]

            price = data["price"]

            min_level = data["min_level"]

            mp_cost = data["mp_cost"]

            if spell in player.healing_spells:

                ownership = " [LEARNED]"
                color = GREEN

            elif player.level < min_level:

                ownership = " [LOCKED]"
                color = GRAY

            else:

                ownership = " [AVAILABLE]"
                color = CYAN

            print(
                f"{color}[{index}] {spell} "
                f"- {price} gold"
                f"{ownership}{RESET}"
            )

            print(
                f"    Level Required: {min_level}"
                f" | MP Cost: {mp_cost}"
            )

            print(
                f"    {data['description']}"
            )

        print("\n[0] Return to main shop")

        choice = get_menu_choice(len(spells))

        if choice == 0:

            return

        spell = spells[choice - 1]

        data = HEALING_SPELLS[spell]

        price = data["price"]

        if spell in player.healing_spells:

            print(
                f"{RED}You already know "
                f"{spell}!{RESET}"
            )

        elif player.level < data["min_level"]:

            print(
                f"{RED}You must reach Level "
                f"{data['min_level']} "
                f"to learn this spell!{RESET}"
            )

        elif player.money >= price:

            player.pay_gold(price)

            player.learn_healing_spell(spell)

            purchase_success(spell, price)

            print(
                f"{GREEN}You learned "
                f"{spell}!{RESET}"
            )

        else:

            insufficient_gold()

        input("\nPress Enter to continue...")


#######################################################
# GENERIC CONSUMABLE SHOP
#######################################################

def item_shop(player, title, item_database):

    items = list(item_database)

    while True:

        shop_header(title, player)

        for index, item in enumerate(
            items,
            start=1
        ):

            data = item_database[item]

            price = data["price"]

            owned = player.items.get(item, 0)

            if data.get("mp") or data.get("full_mp"):

                color = BLUE

            elif data.get("hp") or data.get("full_hp"):

                color = GREEN

            elif data.get("cure"):

                color = CYAN

            else:

                color = WHITE

            print(
                f"{color}[{index}] {item} "
                f"- {price} gold{RESET}"
            )

            print(
                f"    {data['description']}"
            )

            print(f"    Owned: {owned}")

        print("\n[0] Return to main shop")

        choice = get_menu_choice(len(items))

        if choice == 0:

            return

        item = items[choice - 1]

        price = item_database[item]["price"]

        if player.money >= price:

            player.pay_gold(price)

            player.add_item(item)

            purchase_success(item, price)

            print(
                f"You now own "
                f"{player.items[item]} "
                f"of this item."
            )

        else:

            insufficient_gold()

        input("\nPress Enter to continue...")


#######################################################
# RECOVERY ITEM SHOP
#######################################################

def consumable_shop(player):

    item_shop(
        player,
        "HEALTH AND MANA RECOVERY",
        HEALING_ITEMS
    )


#######################################################
# OFFENSIVE ITEM SHOP
#######################################################

def offensive_item_shop(player):

    item_shop(
        player,
        "OFFENSIVE COMBAT ITEMS",
        OFFENSIVE_ITEMS
    )


#######################################################
# PROTECTIVE EQUIPMENT SHOP
#######################################################

def protective_equipment_shop(player):

    equipment_list = list(
        PROTECTIVE_EQUIPMENT
    )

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
                f"{CYAN}[{index}] {equipment} "
                f"- {price} gold"
                f"{ownership}{RESET}"
            )

            print(f"    {description}")

        print("\n[0] Return to main shop")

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

            for element, affinity in (
                data["affinities"].items()
            ):

                current_affinity = (
                    player.affinities.get(
                        element,
                        "normal"
                    )
                )

                # Stronger protection cannot be
                # replaced by weaker protection.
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

            purchase_success(
                equipment,
                price
            )

        else:

            insufficient_gold()

        input("\nPress Enter to continue...")


#######################################################
# SHOP ARTWORK
#######################################################

def display_shop_art():

    print(YELLOW)

    print(r"""
             _______________________
            /_______________________\
           /_________________________\
           |   MAGIC & EQUIPMENT     |
           |_________________________|
           |  ___   ___   ___   ___  |
           | |___| |___| |___| |___| |
           |                         |
           |   O      O      O       |
           |  / \    / \    / \      |
           |_________________________|
           |_________________________|
    """)

    print(RESET)


#######################################################
# MAIN SHOP
#######################################################

def shop(player: Player):

    while not player.has_crown:

        shop_header(
            "ROCK, PAPER, SCISSORS EMPORIUM",
            player
        )

        display_shop_art()

        print(
            '"Welcome, adventurer! '
            'Prepare yourself for the battles ahead."'
        )

        print()

        print(
            f"{YELLOW}[1] Original Equipment "
            f"and Crown{RESET}"
        )

        print(
            f"{PURPLE}[2] Elemental Skill "
            f"Scrolls{RESET}"
        )

        print(
            f"{GREEN}[3] Healing and "
            f"Support Magic{RESET}"
        )

        print(
            f"{BLUE}[4] Health and Mana "
            f"Recovery Items{RESET}"
        )

        print(
            f"{RED}[5] Offensive Combat "
            f"Items{RESET}"
        )

        print(
            f"{CYAN}[6] Elemental "
            f"Protective Equipment{RESET}"
        )

        print("[0] Leave the shop")

        choice = get_menu_choice(6)

        if choice == 1:

            original_equipment_shop(player)

        elif choice == 2:

            elemental_skill_shop(player)

        elif choice == 3:

            healing_spell_shop(player)

        elif choice == 4:

            consumable_shop(player)

        elif choice == 5:

            offensive_item_shop(player)

        elif choice == 6:

            protective_equipment_shop(player)

        elif choice == 0:

            print("You leave the shop.")

            return