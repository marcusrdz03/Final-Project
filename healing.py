#######################################################
# HEALING AND SUPPORT SYSTEM
#######################################################

from ailments import cure_all_statuses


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


#######################################################
# HEALING SPELL DATABASE
#######################################################

HEALING_SPELLS = {
    "Heal": {
        "price": 5,
        "min_level": 1,
        "mp_cost": 5,
        "healing": 15,
        "description": "Restores 15 HP"
    },

    "Greater Heal": {
        "price": 12,
        "min_level": 3,
        "mp_cost": 10,
        "healing": 30,
        "description": "Restores 30 HP"
    },

    "Cleanse": {
        "price": 8,
        "min_level": 2,
        "mp_cost": 6,
        "description": "Removes all status ailments"
    },

    "Regeneration": {
        "price": 15,
        "min_level": 4,
        "mp_cost": 8,
        "healing": 5,
        "duration": 4,
        "description": "Restores 5 HP per turn for 4 turns"
    },

    "Divine Healing": {
        "price": 25,
        "min_level": 6,
        "mp_cost": 20,
        "description": "Fully restores health"
    },

    "Salvation": {
        "price": 40,
        "min_level": 8,
        "mp_cost": 25,
        "description": "Fully restores HP and removes ailments"
    }
}


#######################################################
# RECOVERY ITEM DATABASE
#######################################################

HEALING_ITEMS = {
    "Health Potion": {
        "price": 3,
        "hp": 10,
        "description": "Restores 10 HP"
    },

    "Greater Health Potion": {
        "price": 7,
        "hp": 25,
        "description": "Restores 25 HP"
    },

    "Elixir": {
        "price": 15,
        "full_hp": True,
        "description": "Fully restores HP"
    },

    "Antidote": {
        "price": 2,
        "cure": True,
        "description": "Removes all status ailments"
    },

    "Blessed Water": {
        "price": 5,
        "hp": 15,
        "cure": True,
        "description": "Restores 15 HP and removes ailments"
    },

    "Mana Potion": {
        "price": 5,
        "mp": 15,
        "description": "Restores 15 MP"
    },

    "Greater Mana Potion": {
        "price": 10,
        "mp": 35,
        "description": "Restores 35 MP"
    },

    "Mana Elixir": {
        "price": 18,
        "full_mp": True,
        "description": "Fully restores MP"
    },

    "Spirit Water": {
        "price": 8,
        "hp": 15,
        "mp": 15,
        "description": "Restores 15 HP and 15 MP"
    },

    "Sacred Elixir": {
        "price": 18,
        "hp": 30,
        "mp": 30,
        "description": "Restores 30 HP and 30 MP"
    },

    "Divine Elixir": {
        "price": 25,
        "full_hp": True,
        "full_mp": True,
        "cure": True,
        "description": "Fully restores HP and MP and cures ailments"
    }
}


#######################################################
# ELEMENTAL MANA COSTS
#######################################################

ELEMENT_MP_COSTS = {
    "Fire": 4,
    "Ice": 4,
    "Lightning": 5,
    "Wind": 3,
    "Earth": 6,
    "Light": 6,
    "Dark": 6,
    "Almighty": 8
}


#######################################################
# HEALTH RECOVERY
#######################################################

def restore_health(player, amount):

    old_health = player.health

    player.heal(amount)

    recovered = player.health - old_health

    print(
        f"{GREEN}You recovered "
        f"{recovered} HP!{RESET}"
    )

    return recovered


#######################################################
# MANA RECOVERY
#######################################################

def restore_mana(player, amount):

    old_mana = player.mana

    player.mana = min(
        player.max_mana,
        player.mana + max(0, amount)
    )

    recovered = player.mana - old_mana

    print(
        f"{BLUE}You recovered "
        f"{recovered} MP!{RESET}"
    )

    return recovered


#######################################################
# MANA CONSUMPTION
#######################################################

def spend_mana(player, amount):

    if amount < 0:
        return False

    if player.mana < amount:

        print(
            f"{RED}You do not have enough MP!{RESET}"
        )

        print(f"Required MP: {amount}")
        print(f"Available MP: {player.mana}")

        return False

    player.mana -= amount

    print(
        f"{BLUE}MP consumed: {amount}{RESET}"
    )

    return True


#######################################################
# HEALING SPELLS
#######################################################

def cast_healing_spell(player, spell):

    if spell not in HEALING_SPELLS:

        print("Unknown healing spell.")
        return False

    if spell not in player.healing_spells:

        print("You have not learned this spell.")
        return False

    data = HEALING_SPELLS[spell]

    if player.level < data["min_level"]:

        print("Your level is too low to cast this spell.")
        return False

    # Prevent wasting mana on unnecessary healing.
    if spell in ["Heal", "Greater Heal", "Divine Healing"]:

        if player.health >= player.max_health:

            print("Your health is already full.")
            return False

    if spell == "Cleanse":

        if not player.status_effects:

            print("You have no active ailments.")
            return False

    if spell == "Salvation":

        if (
            player.health >= player.max_health
            and not player.status_effects
        ):

            print("You do not require healing.")
            return False

    # Prevent wasting mana when regeneration
    # is already active for its maximum duration.
    if spell == "Regeneration":

        if player.regeneration_turns >= data["duration"]:

            print("Regeneration is already fully active.")
            return False

    # Spend mana only after validation.
    if not spend_mana(player, data["mp_cost"]):

        return False

    print()

    print(
        f"{GREEN}{player.name} "
        f"casts {spell}!{RESET}"
    )

    if spell == "Heal":

        restore_health(player, data["healing"])

    elif spell == "Greater Heal":

        restore_health(player, data["healing"])

    elif spell == "Cleanse":

        cure_all_statuses(player)

    elif spell == "Regeneration":

        player.regeneration_turns = data["duration"]

        player.regeneration_amount = data["healing"]

        print(
            f"{GREEN}Regeneration activated!{RESET}"
        )

        print(
            f"You will recover {data['healing']} HP "
            f"per turn for {data['duration']} turns."
        )

    elif spell == "Divine Healing":

        restore_health(player, player.max_health)

    elif spell == "Salvation":

        restore_health(player, player.max_health)

        if player.status_effects:

            cure_all_statuses(player)

        print(
            f"{WHITE}Divine light surrounds you!{RESET}"
        )

    return True


#######################################################
# REGENERATION
#######################################################

def process_regeneration(player):

    if player.health <= 0:

        return

    if player.regeneration_turns <= 0:

        return

    print()
    print(f"{GREEN}REGENERATION{RESET}")

    restore_health(
        player,
        player.regeneration_amount
    )

    player.regeneration_turns -= 1

    if player.regeneration_turns == 0:

        player.regeneration_amount = 0

        print(
            f"{YELLOW}Regeneration has expired.{RESET}"
        )

    else:

        print(
            f"Regeneration remaining: "
            f"{player.regeneration_turns} turn(s)"
        )


#######################################################
# RECOVERY ITEM VALIDATION
#######################################################

def recovery_item_needed(player, item):

    if item not in HEALING_ITEMS:

        return False

    data = HEALING_ITEMS[item]

    needs_health = (
        player.health < player.max_health
        and (
            data.get("hp", 0) > 0
            or data.get("full_hp", False)
        )
    )

    needs_mana = (
        player.mana < player.max_mana
        and (
            data.get("mp", 0) > 0
            or data.get("full_mp", False)
        )
    )

    needs_cure = (
        bool(player.status_effects)
        and data.get("cure", False)
    )

    return needs_health or needs_mana or needs_cure


#######################################################
# USE RECOVERY ITEM
#######################################################

def use_healing_item(player, item):

    if item not in HEALING_ITEMS:

        print("Unknown recovery item.")
        return False

    if player.items.get(item, 0) <= 0:

        print("You do not own this item.")
        return False

    if not recovery_item_needed(player, item):

        print(
            f"{YELLOW}You do not currently "
            f"need this item.{RESET}"
        )

        return False

    # Remove the item only after validation.
    if not player.remove_item(item):

        return False

    data = HEALING_ITEMS[item]

    print()

    print(
        f"{GREEN}You used {item}!{RESET}"
    )

    ###################################################
    # HEALTH RESTORATION
    ###################################################

    if data.get("full_hp", False):

        restore_health(player, player.max_health)

    elif data.get("hp", 0) > 0:

        restore_health(player, data["hp"])

    ###################################################
    # MANA RESTORATION
    ###################################################

    if data.get("full_mp", False):

        restore_mana(player, player.max_mana)

    elif data.get("mp", 0) > 0:

        restore_mana(player, data["mp"])

    ###################################################
    # STATUS AILMENT REMOVAL
    ###################################################

    if data.get("cure", False):

        if player.status_effects:

            cure_all_statuses(player)

    return True


#######################################################
# MANA BAR
#######################################################

def display_mana_bar(player):

    bar_length = 25

    mana_ratio = player.mana / player.max_mana

    filled = max(
        0,
        min(bar_length, int(mana_ratio * bar_length))
    )

    empty = bar_length - filled

    bar = "#" * filled + "-" * empty

    print(
        f"MP: {BLUE}[{bar}]{RESET} "
        f"{player.mana}/{player.max_mana}"
    )