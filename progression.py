#######################################################
# PLAYER PROGRESSION SYSTEM
#######################################################

RESET = "\033[0m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
PURPLE = "\033[95m"
CYAN = "\033[96m"
BLUE = "\033[94m"

MAX_LEVEL = 10

XP_THRESHOLDS = {
    1: 0,
    2: 100,
    3: 250,
    4: 450,
    5: 700,
    6: 1000,
    7: 1350,
    8: 1750,
    9: 2200,
    10: 2700
}


#######################################################
# ENEMY UNLOCKS
#######################################################

ENEMY_UNLOCKS = {
    1: [
        "Flame Slime",
        "Frost Knight",
        "Storm Harpy",
        "Forest Imp"
    ],

    2: [
        "Inferno Demon",
        "Thunder Wraith",
        "Venom Spider"
    ],

    3: [
        "Ancient Golem",
        "Phantom Samurai",
        "Crystal Serpent"
    ],

    4: [
        "Celestial Guardian",
        "Volcanic Titan"
    ],

    5: [
        "Shadow Reaper",
        "Thunder Dragon",
        "Fallen Angel"
    ],

    6: [
        "Frost Leviathan",
        "Chaos Sorcerer",
        "Void Behemoth"
    ],

    7: [
        "Seraph of Judgment",
        "Abyssal King"
    ]
}


#######################################################
# HEALING SPELL UNLOCKS
#######################################################

SPELL_UNLOCKS = {
    2: ["Cleanse"],
    3: ["Greater Heal"],
    4: ["Regeneration"],
    6: ["Divine Healing"],
    8: ["Salvation"]
}


#######################################################
# LEVEL UP
#######################################################

def level_up(player):

    if player.level >= MAX_LEVEL:
        return

    previous_level = player.level

    player.level += 1

    # Permanent stat improvements.
    player.max_health += 5
    player.max_mana += 5

    player.min_damage += 1
    player.max_damage += 2

    player.elemental_bonus += 1

    # Fully restore health and mana.
    player.refill_health()
    player.refill_mana()

    print()
    print(f"{YELLOW}{'=' * 55}{RESET}")
    print(f"{YELLOW}{'LEVEL UP!'.center(55)}{RESET}")
    print(f"{YELLOW}{'=' * 55}{RESET}")

    print(YELLOW)

    print(r"""
                   *
                  ***
                 *****
                *******
               *********
                   |
                   |
                   |
    """)

    print(RESET)

    print(
        f"{PURPLE}Level {previous_level} "
        f"-> Level {player.level}{RESET}"
    )

    print(f"{GREEN}+5 Maximum Health{RESET}")
    print(f"{BLUE}+5 Maximum Mana{RESET}")

    print(
        f"{GREEN}+1 Minimum Physical Damage{RESET}"
    )

    print(
        f"{GREEN}+2 Maximum Physical Damage{RESET}"
    )

    print(
        f"{GREEN}+1 Elemental Damage{RESET}"
    )

    print()

    print(
        f"{GREEN}Health fully restored!{RESET}"
    )

    print(
        f"{BLUE}Mana fully restored!{RESET}"
    )

    print(
        f"HP: {player.health}/{player.max_health}"
    )

    print(
        f"MP: {player.mana}/{player.max_mana}"
    )

    ###################################################
    # ANNOUNCE NEW ENEMIES
    ###################################################

    if player.level in ENEMY_UNLOCKS:

        print(
            f"\n{CYAN}NEW ENEMIES UNLOCKED!{RESET}"
        )

        for enemy_name in ENEMY_UNLOCKS[player.level]:

            print(f"{CYAN}- {enemy_name}{RESET}")

    ###################################################
    # ANNOUNCE NEW HEALING SPELLS
    ###################################################

    if player.level in SPELL_UNLOCKS:

        print(
            f"\n{GREEN}NEW HEALING SPELLS AVAILABLE!"
            f"{RESET}"
        )

        for spell in SPELL_UNLOCKS[player.level]:

            print(f"{GREEN}- {spell}{RESET}")

        print(
            "Visit the store to purchase these spells."
        )

    ###################################################
    # FINAL BOSS ANNOUNCEMENT
    ###################################################

    if player.level == 7:

        print()
        print(f"{PURPLE}{'=' * 55}{RESET}")

        print(
            f"{PURPLE}THE ABYSSAL KING HAS AWAKENED!"
            f"{RESET}"
        )

        print(
            "Defeat the Abyssal King and obtain "
            "the Crown of the Three Hands."
        )

        print(f"{PURPLE}{'=' * 55}{RESET}")

    ###################################################
    # MAXIMUM LEVEL
    ###################################################

    if player.level == MAX_LEVEL:

        print(
            f"{YELLOW}Maximum level reached!{RESET}"
        )

    print("=" * 55)


#######################################################
# EXPERIENCE REWARDS
#######################################################

def award_xp(player, amount):

    if amount <= 0:
        return

    player.xp += amount

    print(
        f"{PURPLE}You earned "
        f"{amount} experience points!{RESET}"
    )

    # Support multiple level-ups.
    while player.level < MAX_LEVEL:

        next_level = player.level + 1

        required_xp = XP_THRESHOLDS[next_level]

        if player.xp >= required_xp:

            level_up(player)

        else:

            break


#######################################################
# EXPERIENCE CALCULATIONS
#######################################################

def xp_to_next_level(player):

    if player.level >= MAX_LEVEL:
        return 0

    required_xp = XP_THRESHOLDS[
        player.level + 1
    ]

    return max(
        0,
        required_xp - player.xp
    )


def xp_progress(player):

    if player.level >= MAX_LEVEL:
        return 1.0

    current_threshold = XP_THRESHOLDS[
        player.level
    ]

    next_threshold = XP_THRESHOLDS[
        player.level + 1
    ]

    earned_xp = (
        player.xp - current_threshold
    )

    required_xp = (
        next_threshold - current_threshold
    )

    progress = earned_xp / required_xp

    return max(
        0.0,
        min(1.0, progress)
    )


#######################################################
# EXPERIENCE BAR
#######################################################

def display_xp_bar(player):

    bar_length = 25

    if player.level >= MAX_LEVEL:

        bar = "#" * bar_length

        print(
            f"XP: {PURPLE}[{bar}]{RESET} "
            f"MAX LEVEL"
        )

        print(f"Total XP: {player.xp}")

        return

    progress = xp_progress(player)

    filled = int(progress * bar_length)

    empty = bar_length - filled

    bar = "#" * filled + "-" * empty

    current_threshold = XP_THRESHOLDS[
        player.level
    ]

    next_threshold = XP_THRESHOLDS[
        player.level + 1
    ]

    earned_xp = (
        player.xp - current_threshold
    )

    required_xp = (
        next_threshold - current_threshold
    )

    print(
        f"XP: {PURPLE}[{bar}]{RESET} "
        f"{earned_xp}/{required_xp}"
    )

    print(f"Total XP: {player.xp}")

    print(
        f"XP until Level {player.level + 1}: "
        f"{xp_to_next_level(player)}"
    )