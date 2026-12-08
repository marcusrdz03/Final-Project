import sys
import random

from game_utils import Player, Enemy
from enemies import create_enemy
from gamble import double_or_nothing

from enemy_art import (
    display_encounter,
    get_enemy_difficulty
)

from progression import (
    award_xp,
    display_xp_bar
)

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
    wake_from_sleep
)

from healing import (
    HEALING_SPELLS,
    HEALING_ITEMS,
    ELEMENT_MP_COSTS,
    cast_healing_spell,
    use_healing_item,
    process_regeneration,
    spend_mana,
    restore_mana,
    display_mana_bar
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
GRAY = "\033[90m"
ORANGE = "\033[38;5;208m"

RPS_MANA_REWARD = 3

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
# HEALTH BARS
#######################################################

def health_bar(character):

    bar_length = 25

    current_health = max(0, character.health)

    health_ratio = current_health / character.max_health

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
        f"{character.name} - Lv. {character.level}"
    )

    print(
        f"HP: {color}[{bar}]{RESET} "
        f"{current_health}/{character.max_health}"
    )


#######################################################
# BATTLE DISPLAY
#######################################################

def display_battle(player: Player, enemy: Enemy):

    difficulty, difficulty_color = (
        get_enemy_difficulty(player, enemy)
    )

    print()
    print(difficulty_color + "=" * 55 + RESET)

    if enemy.is_boss:

        print(
            f"{PURPLE}{'BOSS BATTLE'.center(55)}{RESET}"
        )

    else:

        print(
            difficulty_color
            + "ELEMENTAL BATTLE".center(55)
            + RESET
        )

    print(difficulty_color + "=" * 55 + RESET)

    print(
        f"{difficulty_color}"
        f"Enemy Difficulty: {difficulty}{RESET}"
    )

    print()

    health_bar(enemy)

    if enemy.status_effects:

        print(f"{RED}Enemy ailments:{RESET}")

        for status, turns in enemy.status_effects.items():

            print(f"  - {status}: {turns} turn(s)")

    print()
    print("-" * 55)

    health_bar(player)

    display_mana_bar(player)

    display_xp_bar(player)

    if player.money < 0:

        print(
            f"{RED}Debt: "
            f"{abs(player.money)} gold{RESET}"
        )

    else:

        print(
            f"{YELLOW}Gold: {player.money}{RESET}"
        )

    if player.status_effects:

        print(f"{RED}Your ailments:{RESET}")

        for status, turns in player.status_effects.items():

            print(f"  - {status}: {turns} turn(s)")

    if player.regeneration_turns > 0:

        print(
            f"{GREEN}Regeneration: "
            f"{player.regeneration_amount} HP per turn "
            f"({player.regeneration_turns} turns left)"
            f"{RESET}"
        )

    print(difficulty_color + "=" * 55 + RESET)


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

        if isinstance(attacker, Player):

            base_damage = (
                ELEMENT_POWER[element]
                + attacker.elemental_bonus
            )

        elif isinstance(attacker, Enemy):

            base_damage = random.randint(
                attacker.min_damage,
                attacker.max_damage
            )

        else:

            base_damage = ELEMENT_POWER[element]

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

        # Reward successful physical attacks with mana.
        if player.mana < player.max_mana:

            print(
                f"{BLUE}Your successful attack "
                f"restores magical energy!{RESET}"
            )

            restore_mana(
                player,
                RPS_MANA_REWARD
            )

    elif outcome == 2:

        print("Your physical attack missed!")

    else:

        print("Your physical attack was blocked!")


#######################################################
# HEALING SPELL MENU
#######################################################

def healing_spell_menu(player):

    spells = player.healing_spells

    if not spells:

        print("You have not learned any healing spells.")

        return False

    while True:

        print()
        print(f"{GREEN}HEALING AND SUPPORT MAGIC{RESET}")
        print("-" * 55)

        print(
            f"{BLUE}Available MP: "
            f"{player.mana}/{player.max_mana}{RESET}"
        )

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

        print("[0] Cancel")

        valid_choices = [
            str(number)
            for number in range(len(spells) + 1)
        ]

        choice = input("\nChoose a healing spell: ")

        while choice not in valid_choices:

            choice = input("Invalid spell. Try again: ")

        if choice == "0":

            return False

        spell = spells[int(choice) - 1]

        if cast_healing_spell(player, spell):

            return True


#######################################################
# COMBAT ITEMS
#######################################################

OFFENSIVE_ITEMS = {
    "Fire Bomb": "Fire",
    "Ice Bomb": "Ice",
    "Thunder Bomb": "Lightning",
    "Sleep Powder": "Sleep",
    "Confusion Powder": "Confusion"
}


def use_item(
    player,
    enemy,
    damage_multiplier=1.0,
    confused=False
):

    available_items = []

    for item, quantity in player.items.items():

        if quantity > 0:

            if (
                item in HEALING_ITEMS
                or item in OFFENSIVE_ITEMS
            ):

                available_items.append(item)

    if not available_items:

        print("You do not have any usable items.")

        return False

    print()
    print(f"{GREEN}ITEM INVENTORY{RESET}")
    print("-" * 55)

    for index, item in enumerate(
        available_items,
        start=1
    ):

        print(
            f"[{index}] {item} "
            f"x{player.items[item]}"
        )

        if item in HEALING_ITEMS:

            print(
                f"    "
                f"{HEALING_ITEMS[item]['description']}"
            )

        elif item.endswith("Bomb"):

            print(
                "    Deals 12 base elemental damage"
            )

        elif item.endswith("Powder"):

            print(
                f"    Inflicts {OFFENSIVE_ITEMS[item]}"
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

    ###################################################
    # RECOVERY ITEMS
    ###################################################

    if item in HEALING_ITEMS:

        return use_healing_item(
            player,
            item
        )

    ###################################################
    # OFFENSIVE ITEMS
    ###################################################

    if not player.remove_item(item):

        return False

    print(f"You used {item}!")

    if item.endswith("Bomb"):

        element = OFFENSIVE_ITEMS[item]

        # Bombs do not consume mana.
        elemental_attack(
            player,
            enemy,
            element,
            damage_multiplier,
            confused,
            base_damage=12
        )

    elif item.endswith("Powder"):

        status = OFFENSIVE_ITEMS[item]

        target = player if confused else enemy

        apply_status(target, status)

    return True


#######################################################
# PLAYER TURN
#######################################################

def player_turn(player: Player, enemy: Enemy):

    # Regeneration restores health at the start
    # of the player's turn.
    process_regeneration(player)

    # Preserve ailments before their durations decrease.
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
            f"{RED}You are unable to escape!{RESET}"
        )

        return "continue"

    escape_chance = calculate_escape_chance(
        player,
        enemy,
        active_statuses
    )

    while True:

        print()
        print(f"{CYAN}CHOOSE YOUR ACTION{RESET}")
        print("-" * 55)

        print(
            f"{GREEN}HP: {player.health}/"
            f"{player.max_health}{RESET}"
        )

        print(
            f"{BLUE}MP: {player.mana}/"
            f"{player.max_mana}{RESET}"
        )

        print()

        print(
            f"[1] Physical Attack (RPS) "
            f"| Damage: {player.min_damage}"
            f"-{player.max_damage}"
        )

        print(
            f"    {BLUE}Free | Winning restores "
            f"{RPS_MANA_REWARD} MP{RESET}"
        )

        ################################################
        # ELEMENTAL SKILL OPTIONS
        ################################################

        for index, skill in enumerate(
            player.skills,
            start=2
        ):

            power = (
                ELEMENT_POWER[skill]
                + player.elemental_bonus
            )

            mp_cost = ELEMENT_MP_COSTS[skill]

            if player.mana >= mp_cost:

                color = ELEMENT_COLORS.get(
                    skill,
                    WHITE
                )

                unavailable = ""

            else:

                color = GRAY

                unavailable = " [INSUFFICIENT MP]"

            print(
                f"{color}[{index}] {skill} "
                f"| Power: {power} "
                f"| {mp_cost} MP"
                f"{unavailable}{RESET}"
            )

        ################################################
        # ADDITIONAL MENU OPTIONS
        ################################################

        healing_choice = len(player.skills) + 2

        item_choice = len(player.skills) + 3

        flee_choice = len(player.skills) + 4

        print(
            f"{GREEN}[{healing_choice}] "
            f"Healing and Support Spells{RESET}"
        )

        print(
            f"{YELLOW}[{item_choice}] "
            f"Use Item{RESET}"
        )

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

        ################################################
        # PHYSICAL ATTACK
        ################################################

        if choice == 1:

            physical_attack(
                player,
                enemy,
                multiplier,
                confused
            )

            return "continue"

        ################################################
        # HEALING SPELL
        ################################################

        elif choice == healing_choice:

            if healing_spell_menu(player):

                return "continue"

        ################################################
        # USE ITEM
        ################################################

        elif choice == item_choice:

            if use_item(
                player,
                enemy,
                multiplier,
                confused
            ):

                return "continue"

        ################################################
        # FLEE
        ################################################

        elif choice == flee_choice:

            escaped = attempt_escape(
                player,
                enemy,
                active_statuses
            )

            if escaped:

                player.record_escape()

                player.clear_regeneration()

                flee()

                return "fled"

            print(
                f"{RED}You lost your turn "
                f"trying to escape!{RESET}"
            )

            return "continue"

        ################################################
        # ELEMENTAL ATTACK
        ################################################

        else:

            element = player.skills[choice - 2]

            mp_cost = ELEMENT_MP_COSTS[element]

            # Insufficient mana does not consume a turn.
            if not spend_mana(player, mp_cost):

                continue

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

    skill_chance = 80 if enemy.is_boss else 60

    if (
        enemy.skills
        and random.randint(1, 100) <= skill_chance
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
# ESCAPE
#######################################################

def flee():

    print(
        f"{YELLOW}You fled the battle "
        f"and returned to town!{RESET}"
    )


#######################################################
# DEFEAT
#######################################################

def defeat():

    print()
    print(f"{RED}{'=' * 55}{RESET}")
    print(f"{RED}{'GAME OVER'.center(55)}{RESET}")
    print(f"{RED}{'=' * 55}{RESET}")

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


#######################################################
# VICTORY
#######################################################

def victory(player: Player, enemy: Enemy):

    player.clear_regeneration()

    print()
    print(f"{GREEN}{'=' * 55}{RESET}")
    print(f"{GREEN}{'VICTORY!'.center(55)}{RESET}")
    print(f"{GREEN}{'=' * 55}{RESET}")

    print(YELLOW)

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

    print(
        f"You defeated {enemy.name} "
        f"(Level {enemy.level})!"
    )

    first_boss_defeat = (
        enemy.name == "Abyssal King"
        and not player.defeated_abyssal_king
    )

    player.record_victory(enemy.name)

    ###################################################
    # GOLD REWARDS
    ###################################################

    gold = random.randint(8, 15)

    gold += (enemy.level - 1) * 2

    if first_boss_defeat:

        gold += 40

    print(
        f"{YELLOW}You earned {gold} gold!{RESET}"
    )

    previous_debt = max(0, -player.money)

    player.money += gold

    ###################################################
    # DEBT REPAYMENT
    ###################################################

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

    ###################################################
    # EXPERIENCE REWARDS
    ###################################################

    award_xp(player, enemy.xp_reward)

    print(
        f"\nTotal Victories: {player.battles_won}"
    )

    ###################################################
    # FINAL BOSS COMPLETION
    ###################################################

    if first_boss_defeat:

        print()
        print(f"{PURPLE}{'=' * 55}{RESET}")

        print(
            f"{PURPLE}"
            f"{'THE ABYSSAL KING HAS FALLEN!'.center(55)}"
            f"{RESET}"
        )

        print(f"{PURPLE}{'=' * 55}{RESET}")

        print(
            f"{GREEN}You have defeated "
            f"the final boss!{RESET}"
        )

        print(
            "Return to the store and obtain "
            "the Crown of the Three Hands."
        )

        print(
            f"{YELLOW}Final boss bonus: "
            f"40 gold!{RESET}"
        )

    ###################################################
    # GAMBLING EVENT
    ###################################################

    double_or_nothing(player, gold)


#######################################################
# MAIN BATTLE FUNCTION
#######################################################

def battle(player: Player):

    enemy = create_enemy(player)

    display_encounter(player, enemy)

    fight_run_choice = fight_or_run(
        player,
        enemy
    )

    # Escaping before combat is guaranteed.
    if fight_run_choice == "2":

        player.record_escape()

        player.clear_regeneration()

        flee()

        input("Press Enter to continue...")

        return

    ###################################################
    # BATTLE LOOP
    ###################################################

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

    ###################################################
    # BATTLE RESULTS
    ###################################################

    display_battle(player, enemy)

    if player.health <= 0:

        defeat()

    elif enemy.health <= 0:

        victory(player, enemy)

    input("Press Enter to return to town...")