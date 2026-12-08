import sys
import random

from game_utils import Player, Enemy
from enemies import create_enemy
from gamble import double_or_nothing
from enemy_art import display_enemy_art

from escape import (
    calculate_escape_chance,
    attempt_escape
)

from elements import (
    ELEMENT_POWER,
    calculate_elemental_damage,
    roll_status_effect
)

from ailments import (
    apply_status,
    process_status_effects,
    wake_from_sleep,
    cure_all_statuses
)

from text import (
    FIGHT_RUN_MESSAGE,
    VALID_FIGHT_RUN_CHOICES,
    FIGHT_RUN_REPEAT_MESSAGE,
    RPS_MESSAGE,
    VALID_RPS_CHOICES,
    RPS_REPEAT_MESSAGE
)

from constants import RPS_MAP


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
# HEALTH BARS AND BATTLE DISPLAY
#######################################################

def health_bar(character):

    bar_length = 20

    current_health = max(0, character.health)

    health_ratio = current_health / character.max_health

    filled = min(
        bar_length,
        int(bar_length * health_ratio)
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
        f"{character.name}: "
        f"{color}[{bar}]{RESET} "
        f"{current_health}/{character.max_health} HP"
    )


def display_battle(player: Player, enemy: Enemy):

    print()
    print("=" * 55)
    print(f"{RED}         ELEMENTAL BATTLE{RESET}")
    print("=" * 55)

    health_bar(enemy)

    if enemy.status_effects:

        print("Enemy ailments:")

        for status, turns in enemy.status_effects.items():

            print(f"  {status}: {turns} turn(s)")

    print()

    health_bar(player)

    if player.money < 0:

        print(
            f"{RED}Debt: "
            f"{abs(player.money)} gold{RESET}"
        )

    else:

        print(f"{YELLOW}Gold: {player.money}{RESET}")

    if player.status_effects:

        print("Your ailments:")

        for status, turns in player.status_effects.items():

            print(f"  {status}: {turns} turn(s)")

    print("=" * 55)


#######################################################
# ORIGINAL BATTLE HELPERS
#######################################################

def check_if_win_or_dead(
    player: Player,
    enemy: Enemy
) -> tuple[bool, str]:

    if player.health <= 0:
        return True, "enemy"

    elif enemy.health <= 0:
        return True, "player"

    return False, ""


def fight_or_run(player: Player, enemy: Enemy) -> str:

    fight_message = FIGHT_RUN_MESSAGE

    fight_message = fight_message.replace(
        "~ENEMYNAME~",
        enemy.name
    )

    fight_message = fight_message.replace(
        "~HEALTH~",
        str(player.health)
    )

    fight_run_choice = input(fight_message)

    while fight_run_choice not in VALID_FIGHT_RUN_CHOICES:

        fight_run_choice = input(
            FIGHT_RUN_REPEAT_MESSAGE
        )

    return fight_run_choice


def determine_rps_winner(
    player_rps_choice: int,
    enemy_rps_choice: int
) -> int:

    player_choice_text = RPS_MAP[player_rps_choice]
    enemy_choice_text = RPS_MAP[enemy_rps_choice]

    print()
    print(f"You picked: {player_choice_text}")
    print(f"They picked: {enemy_choice_text}")
    print()

    if player_rps_choice == enemy_rps_choice:

        print(f"You both chose {player_choice_text}")
        return 3

    elif (
        (player_rps_choice == 1 and enemy_rps_choice == 3)
        or
        (player_rps_choice == 2 and enemy_rps_choice == 1)
        or
        (player_rps_choice == 3 and enemy_rps_choice == 2)
    ):

        print(f"{GREEN}You win the round!{RESET}")
        return 1

    else:

        print(f"{RED}You lose the round!{RESET}")
        return 2


def handle_outcome(
    rps_outcome: int,
    player: Player,
    enemy: Enemy
):

    if rps_outcome == 1:

        damage = random.randint(
            player.min_damage,
            player.max_damage
        )

        enemy.take_damage(damage)
        wake_from_sleep(enemy)

        print(f"You deal {damage} damage!")

    elif rps_outcome == 2:

        damage = random.randint(
            enemy.min_damage,
            enemy.max_damage
        )

        player.take_damage(damage)
        wake_from_sleep(player)

        print(f"You take {damage} damage!")

    else:

        print("No damage was dealt.")


def rps(player: Player, enemy: Enemy) -> int:

    player_rps_choice = input(RPS_MESSAGE)

    while player_rps_choice not in VALID_RPS_CHOICES:

        player_rps_choice = input(
            RPS_REPEAT_MESSAGE
        )

    player_rps_choice = int(player_rps_choice)

    enemy_rps_choice = enemy.rps_choice()

    return determine_rps_winner(
        player_rps_choice,
        enemy_rps_choice
    )


#######################################################
# NULLIFICATION PENALTIES
#######################################################

def null_penalty(attacker):

    if not isinstance(attacker, Player):
        return

    if random.randint(1, 100) > 25:
        return

    owned_items = []

    for item, quantity in attacker.items.items():

        if quantity > 0:
            owned_items.append(item)

    penalties = []

    if owned_items:
        penalties.append("item")

    if attacker.money > 0:
        penalties.append("gold")

    if not penalties:
        return

    penalty = random.choice(penalties)

    if penalty == "item":

        lost_item = random.choice(owned_items)

        attacker.remove_item(lost_item)

        print(
            f"{RED}Nullification penalty! "
            f"You lost one {lost_item}!{RESET}"
        )

    elif penalty == "gold":

        lost_gold = min(
            attacker.money,
            random.randint(1, 3)
        )

        attacker.money -= lost_gold

        print(
            f"{RED}Nullification penalty! "
            f"You lost {lost_gold} gold!{RESET}"
        )


#######################################################
# ELEMENTAL COMBAT
#######################################################

def elemental_attack(
    attacker,
    defender,
    element,
    damage_multiplier=1.0,
    confused=False,
    base_damage=None
):

    color = ELEMENT_COLORS.get(element, WHITE)

    print(
        f"\n{color}{attacker.name} "
        f"casts {element}!{RESET}"
    )

    if base_damage is None:

        base_damage = ELEMENT_POWER[element]

        if isinstance(attacker, Enemy):

            base_damage = random.randint(
                attacker.min_damage,
                attacker.max_damage
            )

    base_damage = max(
        1,
        int(base_damage * damage_multiplier)
    )

    if confused:

        defender = attacker

        print(
            f"{PURPLE}{attacker.name} attacks "
            f"themselves in confusion!{RESET}"
        )

    damage, affinity = calculate_elemental_damage(
        base_damage,
        element,
        defender.affinities
    )

    if affinity == "weak":

        print(
            f"{GREEN}WEAKNESS EXPLOITED! "
            f"200% damage!{RESET}"
        )

    elif affinity == "resist":

        print(
            f"{YELLOW}ATTACK RESISTED! "
            f"50% damage!{RESET}"
        )

    elif affinity == "null":

        print(
            f"{BLUE}ATTACK NULLIFIED! "
            f"No damage dealt!{RESET}"
        )

        null_penalty(attacker)

        return

    elif affinity == "reflect":

        print(
            f"{PURPLE}ATTACK REFLECTED!{RESET}"
        )

        attacker.take_damage(damage)

        print(
            f"{RED}{attacker.name} takes "
            f"{damage} reflected damage!{RESET}"
        )

        if damage > 0:

            wake_from_sleep(attacker)

        status = roll_status_effect(element)

        if attacker.health > 0 and damage > 0:

            apply_status(attacker, status)

        return

    if element == "Almighty":

        print(
            f"{WHITE}Almighty bypasses "
            f"elemental defenses!{RESET}"
        )

    defender.take_damage(damage)

    print(
        f"{color}{defender.name} takes "
        f"{damage} {element} damage!{RESET}"
    )

    if damage > 0:

        wake_from_sleep(defender)

    status = roll_status_effect(element)

    if defender.health > 0 and damage > 0:

        apply_status(defender, status)


#######################################################
# PHYSICAL COMBAT
#######################################################

def physical_attack(
    player,
    enemy,
    damage_multiplier,
    confused
):

    if confused:

        damage = random.randint(
            player.min_damage,
            player.max_damage
        )

        damage = max(
            1,
            int(damage * damage_multiplier)
        )

        player.take_damage(damage)
        wake_from_sleep(player)

        print(
            f"{PURPLE}You attack yourself "
            f"in confusion for {damage} damage!{RESET}"
        )

        return

    outcome = rps(player, enemy)

    if outcome == 1:

        damage = random.randint(
            player.min_damage,
            player.max_damage
        )

        damage = max(
            1,
            int(damage * damage_multiplier)
        )

        enemy.take_damage(damage)
        wake_from_sleep(enemy)

        print(
            f"{GREEN}You deal {damage} "
            f"physical damage!{RESET}"
        )

    elif outcome == 2:

        print("Your physical attack missed!")

    else:

        print("Your physical attack was blocked!")


#######################################################
# COMBAT ITEMS
#######################################################

def use_item(
    player,
    enemy,
    damage_multiplier=1.0,
    confused=False
):

    available_items = []

    for item, quantity in player.items.items():

        if quantity > 0:
            available_items.append(item)

    if not available_items:

        print("You do not have any usable items.")

        return False

    print("\nITEM INVENTORY")

    for index, item in enumerate(
        available_items,
        start=1
    ):

        print(
            f"[{index}] {item} "
            f"x{player.items[item]}"
        )

    print("[0] Cancel")

    choice = input("Choose an item: ")

    valid_choices = [
        str(number)
        for number in range(len(available_items) + 1)
    ]

    while choice not in valid_choices:

        choice = input("Enter a valid item number: ")

    if choice == "0":

        return False

    item = available_items[int(choice) - 1]

    supported_items = [
        "Health Potion",
        "Antidote",
        "Fire Bomb",
        "Ice Bomb",
        "Thunder Bomb",
        "Sleep Powder",
        "Confusion Powder"
    ]

    if item not in supported_items:

        print("This item cannot be used during combat.")

        return False

    if not player.remove_item(item):

        return False

    print(f"You used {item}!")

    if item == "Health Potion":

        old_health = player.health

        player.heal(10)

        recovered = player.health - old_health

        print(
            f"{GREEN}You recovered "
            f"{recovered} HP!{RESET}"
        )

    elif item == "Antidote":

        cure_all_statuses(player)

    elif item == "Fire Bomb":

        elemental_attack(
            player, enemy, "Fire",
            damage_multiplier, confused,
            base_damage=12
        )

    elif item == "Ice Bomb":

        elemental_attack(
            player, enemy, "Ice",
            damage_multiplier, confused,
            base_damage=12
        )

    elif item == "Thunder Bomb":

        elemental_attack(
            player, enemy, "Lightning",
            damage_multiplier, confused,
            base_damage=12
        )

    elif item == "Sleep Powder":

        target = player if confused else enemy

        apply_status(target, "Sleep")

    elif item == "Confusion Powder":

        target = player if confused else enemy

        apply_status(target, "Confusion")

    return True


#######################################################
# PLAYER TURN
#######################################################

def player_turn(player: Player, enemy: Enemy):

    # Save active ailments before their durations decrease.
    active_statuses = player.status_effects.copy()

    can_attack, confused, multiplier = (
        process_status_effects(player)
    )

    if player.health <= 0:

        return "continue"

    if not can_attack:

        print(
            f"{RED}You cannot act this turn!{RESET}"
        )

        print(
            f"{RED}You are also unable to escape!{RESET}"
        )

        return "continue"

    # Calculate escape chance using ailments that
    # were active at the beginning of this turn.
    escape_chance = calculate_escape_chance(
        player,
        enemy,
        active_statuses
    )

    while True:

        print("\nCHOOSE YOUR ACTION")

        print("[1] Physical Attack (RPS)")

        for index, skill in enumerate(
            player.skills,
            start=2
        ):

            color = ELEMENT_COLORS.get(
                skill,
                WHITE
            )

            print(
                f"{color}[{index}] {skill} "
                f"(Power: {ELEMENT_POWER[skill]})"
                f"{RESET}"
            )

        item_choice = len(player.skills) + 2
        flee_choice = len(player.skills) + 3

        print(f"[{item_choice}] Use Item")

        # Color the escape option according to its chance.
        if escape_chance >= 70:

            escape_color = GREEN

        elif escape_chance >= 40:

            escape_color = YELLOW

        else:

            escape_color = RED

        print(
            f"{escape_color}[{flee_choice}] Flee "
            f"({escape_chance}% success chance){RESET}"
        )

        choice = input("\nYour choice: ")

        valid_choices = [
            str(number)
            for number in range(1, flee_choice + 1)
        ]

        while choice not in valid_choices:

            choice = input("Enter a valid action: ")

        choice = int(choice)

        # Physical attack.
        if choice == 1:

            physical_attack(
                player,
                enemy,
                multiplier,
                confused
            )

            return "continue"

        # Consumable item.
        elif choice == item_choice:

            if use_item(
                player,
                enemy,
                multiplier,
                confused
            ):

                return "continue"

        # Attempt to escape.
        elif choice == flee_choice:

            escaped = attempt_escape(
                player,
                enemy,
                active_statuses
            )

            if escaped:

                flee()

                return "fled"

            # Failed escape consumes the player's turn.
            # The enemy will attack next.
            print(
                f"{RED}You lost your turn "
                f"trying to escape!{RESET}"
            )

            return "continue"

        # Elemental attack.
        else:

            element = player.skills[choice - 2]

            elemental_attack(
                player,
                enemy,
                element,
                multiplier,
                confused
            )

            return "continue"


#######################################################
# ENEMY TURN
#######################################################

def enemy_turn(player: Player, enemy: Enemy):

    can_attack, confused, multiplier = (
        process_status_effects(enemy)
    )

    if enemy.health <= 0:

        return

    if not can_attack:

        print(
            f"{GREEN}{enemy.name} cannot "
            f"act this turn!{RESET}"
        )

        return

    if (
        enemy.skills
        and random.randint(1, 100) <= 60
    ):

        element = random.choice(enemy.skills)

        elemental_attack(
            enemy,
            player,
            element,
            multiplier,
            confused
        )

    else:

        damage = random.randint(
            enemy.min_damage,
            enemy.max_damage
        )

        damage = max(
            1,
            int(damage * multiplier)
        )

        if confused:

            enemy.take_damage(damage)
            wake_from_sleep(enemy)

            print(
                f"{PURPLE}{enemy.name} attacks "
                f"itself for {damage} damage!{RESET}"
            )

        else:

            player.take_damage(damage)
            wake_from_sleep(player)

            print(
                f"{RED}{enemy.name} deals "
                f"{damage} physical damage "
                f"to you!{RESET}"
            )


#######################################################
# BATTLE RESULTS
#######################################################

def flee():

    print(
        f"{YELLOW}You fled the battle "
        f"and returned to town!{RESET}"
    )


def defeat():

    print()
    print(f"{RED}========================{RESET}")
    print(f"{RED}       GAME OVER        {RESET}")
    print(f"{RED}========================{RESET}")

    print(r"""
          ___________
         /           \
        |  X       X  |
        |      ^      |
        |    _____    |
         \___________/
            | | |
            |_ _|
    """)

    print("Your health has reached zero.")

    input("Press Enter to exit...")

    sys.exit()


def victory(player: Player, enemy: Enemy):

    print()

    print(f"{GREEN}========================{RESET}")
    print(f"{GREEN}        VICTORY!        {RESET}")
    print(f"{GREEN}========================{RESET}")

    print(f"{YELLOW}")

    print(r"""
          ___________
         |           |
      ___|           |___
     /   |           |   \
     \   |           |   /
      \__|___________|__/
           \       /
            \_____/
               |
               |
           ____|____
          |_________|
    """)

    print(RESET)

    print(f"You defeated {enemy.name}!")

    gold = random.randint(8, 15)

    print(
        f"{YELLOW}You earned {gold} gold!{RESET}"
    )

    previous_debt = max(0, -player.money)

    player.money += gold

    if previous_debt > 0:

        remaining_debt = max(0, -player.money)

        debt_paid = previous_debt - remaining_debt

        print(
            f"{GREEN}You paid off "
            f"{debt_paid} gold of debt!{RESET}"
        )

        if remaining_debt == 0:

            print(
                f"{GREEN}You are now debt-free!{RESET}"
            )

        else:

            print(
                f"{RED}Remaining debt: "
                f"{remaining_debt} gold{RESET}"
            )

    double_or_nothing(player, gold)


#######################################################
# MAIN BATTLE FUNCTION
#######################################################

def battle(player: Player):

    enemy = create_enemy()

    print()
    print("=" * 55)

    print(
        f"{RED}A wild {enemy.name} "
        f"has appeared!{RESET}"
    )

    display_enemy_art(enemy.name)

    print("=" * 55)

    fight_run_choice = fight_or_run(
        player,
        enemy
    )

    # Escaping before combat begins is guaranteed.
    if fight_run_choice == "2":

        flee()

        input("Press Enter to continue...")

        return

    while player.health > 0 and enemy.health > 0:

        display_battle(player, enemy)

        action = player_turn(player, enemy)

        if action == "fled":

            input("Press Enter to continue...")

            return

        if player.health <= 0 or enemy.health <= 0:

            break

        enemy_turn(player, enemy)

        if player.health <= 0 or enemy.health <= 0:

            break

        input("\nPress Enter for the next turn...")

    display_battle(player, enemy)

    if player.health <= 0:

        defeat()

    elif enemy.health <= 0:

        victory(player, enemy)

    input("Press Enter to return to town...")