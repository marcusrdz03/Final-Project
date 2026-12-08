import sys
import random

from game_utils import Player, Enemy
from enemies import create_enemy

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
    "Earth": YELLOW,
    "Light": WHITE,
    "Dark": PURPLE,
    "Almighty": WHITE
}


#######################################################
# HEALTH BARS AND BATTLE DISPLAY
#######################################################

def health_bar(character):
    """Display a character's current health."""

    bar_length = 20

    current_health = max(0, character.health)

    health_ratio = current_health / character.max_health

    filled = int(bar_length * health_ratio)
    filled = min(bar_length, filled)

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
    """Display battle statistics and active ailments."""

    print()
    print("=" * 50)
    print(f"{RED}       ELEMENTAL BATTLE{RESET}")
    print("=" * 50)

    health_bar(enemy)

    if enemy.status_effects:
        print("Enemy ailments:")

        for status, turns in enemy.status_effects.items():
            print(f"  {status}: {turns} turn(s)")

    print()

    health_bar(player)

    print(f"{YELLOW}Gold: {player.money}{RESET}")

    if player.status_effects:
        print("Your ailments:")

        for status, turns in player.status_effects.items():
            print(f"  {status}: {turns} turn(s)")

    print("=" * 50)


#######################################################
# ORIGINAL BATTLE HELPERS
#######################################################

def check_if_win_or_dead(
    player: Player,
    enemy: Enemy
) -> tuple[bool, str]:
    """Determine whether either character is defeated."""

    fights_over = False
    winner = ""

    if enemy.health <= 0:
        fights_over = True
        winner = "player"

    elif player.health <= 0:
        fights_over = True
        winner = "enemy"

    return fights_over, winner


def fight_or_run(player: Player, enemy: Enemy) -> str:
    """Ask the player whether to fight or run."""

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
    """Determine the winner of a physical attack round."""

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
    """Apply the original RPS damage."""

    if rps_outcome == 1:

        dmg_amount = random.randint(
            player.min_damage,
            player.max_damage
        )

        enemy.take_damage(dmg_amount)
        wake_from_sleep(enemy)

        print(f"You deal {dmg_amount} damage!")

    elif rps_outcome == 2:

        dmg_amount = random.randint(
            enemy.min_damage,
            enemy.max_damage
        )

        player.take_damage(dmg_amount)
        wake_from_sleep(player)

        print(f"You take {dmg_amount} damage!")

    elif rps_outcome == 3:
        print("No damage was dealt.")


def rps(player: Player, enemy: Enemy) -> int:
    """Run one Rock-Paper-Scissors round."""

    player_rps_choice = input(RPS_MESSAGE)

    while player_rps_choice not in VALID_RPS_CHOICES:
        player_rps_choice = input(RPS_REPEAT_MESSAGE)

    player_rps_choice = int(player_rps_choice)

    enemy_rps_choice = enemy.rps_choice()

    return determine_rps_winner(
        player_rps_choice,
        enemy_rps_choice
    )


#######################################################
# ELEMENTAL COMBAT
#######################################################

def null_penalty(attacker):
    """Potentially remove gold or an item after nullification."""

    # Only players have money and consumable inventories.
    if not isinstance(attacker, Player):
        return

    # 25 percent chance of receiving a penalty.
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


def elemental_attack(
    attacker,
    defender,
    element,
    damage_multiplier=1.0,
    confused=False,
    base_damage=None
):
    """Perform an elemental attack."""

    color = ELEMENT_COLORS.get(element, WHITE)

    print(
        f"\n{color}{attacker.name} "
        f"casts {element}!{RESET}"
    )

    if base_damage is None:

        base_damage = ELEMENT_POWER[element]

        # Enemy attacks use their own damage range
        # so early-game enemies are not too powerful.
        if isinstance(attacker, Enemy):

            base_damage = random.randint(
                attacker.min_damage,
                attacker.max_damage
            )

    base_damage = max(
        1,
        int(base_damage * damage_multiplier)
    )

    # Confusion redirects the attack toward the attacker.
    if confused:

        defender = attacker

        print(
            f"{PURPLE}{attacker.name} attacks "
            f"themselves in confusion!{RESET}"
        )

    # Calculate damage using the defender's affinities.
    damage, affinity = calculate_elemental_damage(
        base_damage,
        element,
        defender.affinities
    )

    # Weakness.
    if affinity == "weak":

        print(
            f"{GREEN}WEAKNESS EXPLOITED! "
            f"200% damage!{RESET}"
        )

    # Resistance.
    elif affinity == "resist":

        print(
            f"{YELLOW}ATTACK RESISTED! "
            f"50% damage!{RESET}"
        )

    # Nullification.
    elif affinity == "null":

        print(
            f"{BLUE}ATTACK NULLIFIED! "
            f"No damage dealt!{RESET}"
        )

        null_penalty(attacker)
        return

    # Reflection.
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

    # Almighty bypasses all elemental affinities.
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

    # Roll for the element's status ailment.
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
    """Perform an RPS-based physical attack."""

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
    """Allow the player to use a consumable item."""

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

    # Check whether the selected item is supported.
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
    """Process the player's action."""

    can_attack, confused, multiplier = (
        process_status_effects(player)
    )

    if player.health <= 0:
        return "continue"

    if not can_attack:

        print(
            f"{RED}You cannot act this turn!{RESET}"
        )

        return "continue"

    while True:

        print("\nCHOOSE YOUR ACTION")

        print("[1] Physical Attack (RPS)")

        # Display learned elemental skills.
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
        print(f"[{flee_choice}] Flee")

        choice = input("\nYour choice: ")

        valid_choices = [
            str(number)
            for number in range(1, flee_choice + 1)
        ]

        while choice not in valid_choices:

            choice = input(
                "Enter a valid action: "
            )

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

        # Use an item.
        elif choice == item_choice:

            if use_item(
                player,
                enemy,
                multiplier,
                confused
            ):
                return "continue"

        # Flee the battle.
        elif choice == flee_choice:

            flee()
            return "fled"

        # Use an elemental skill.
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
    """Process an enemy's attack."""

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

    # Enemies have a 60 percent chance to use a skill.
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
    """Return the player to town."""

    print(
        f"{YELLOW}You fled the battle "
        f"and returned to town!{RESET}"
    )


def defeat():
    """End the game after player defeat."""

    print()
    print(f"{RED}========================{RESET}")
    print(f"{RED}       GAME OVER        {RESET}")
    print(f"{RED}========================{RESET}")

    print("Your health has reached zero.")

    input("Press Enter to exit...")

    sys.exit()


def victory(player: Player, enemy: Enemy):
    """Reward the player for defeating an enemy."""

    print()

    print(f"{GREEN}========================{RESET}")
    print(f"{GREEN}        VICTORY!        {RESET}")
    print(f"{GREEN}========================{RESET}")

    print(f"You defeated {enemy.name}!")

    # Increased rewards for stronger elemental enemies.
    gold = random.randint(8, 15)

    print(
        f"{YELLOW}You earned {gold} gold!{RESET}"
    )

    player.money += gold

    # Double or nothing will be connected here later.


#######################################################
# MAIN BATTLE FUNCTION
#######################################################

def battle(player: Player):
    """Run one complete elemental battle encounter."""

    enemy = create_enemy()

    print()
    print("=" * 50)

    print(
        f"{RED}A wild {enemy.name} "
        f"has appeared!{RESET}"
    )

    print("=" * 50)

    fight_run_choice = fight_or_run(
        player,
        enemy
    )

    # Initial flee option.
    if fight_run_choice == "2":

        flee()

        input("Press Enter to continue...")

        return

    # Continue fighting until a character is defeated.
    while player.health > 0 and enemy.health > 0:

        display_battle(player, enemy)

        # Player's turn.
        action = player_turn(player, enemy)

        if action == "fled":

            input("Press Enter to continue...")
            return

        # Check for defeat or victory before enemy attacks.
        if player.health <= 0 or enemy.health <= 0:
            break

        # Enemy's turn.
        enemy_turn(player, enemy)

        if player.health <= 0 or enemy.health <= 0:
            break

        input("\nPress Enter for the next turn...")

    # Display the final battle statistics.
    display_battle(player, enemy)

    if player.health <= 0:

        defeat()

    elif enemy.health <= 0:

        victory(player, enemy)

    input("Press Enter to return to town...")