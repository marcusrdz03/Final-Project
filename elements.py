import random

# Available elemental attack types.
ELEMENTS = [
    "Fire",
    "Ice",
    "Lightning",
    "Wind",
    "Earth",
    "Light",
    "Dark",
    "Almighty"
]

# Base attack power for each element.
ELEMENT_POWER = {
    "Fire": 10,
    "Ice": 9,
    "Lightning": 10,
    "Wind": 8,
    "Earth": 12,
    "Light": 10,
    "Dark": 11,
    "Almighty": 9
}

# Damage multipliers for elemental affinities.
AFFINITY_MULTIPLIERS = {
    "weak": 2.0,
    "normal": 1.0,
    "resist": 0.5,
    "null": 0.0,
    "reflect": 1.0
}

# Elemental status ailments and activation chances.
ELEMENT_EFFECTS = {
    "Fire": ("Burn", 25),
    "Ice": ("Freeze", 20),
    "Lightning": ("Shock", 25),
    "Wind": ("Confusion", 20),
    "Earth": ("Stun", 20),
    "Light": ("Sleep", 15),
    "Dark": ("Anxiety", 25),
    "Almighty": (None, 0)
}


def get_affinity(element, affinities):
    # Almighty bypasses all elemental affinities.
    if element == "Almighty":
        return "normal"

    return affinities.get(element, "normal")


def calculate_elemental_damage(base_damage, element, affinities):
    # Determine the defender's affinity.
    affinity = get_affinity(element, affinities)

    # Get the corresponding damage multiplier.
    multiplier = AFFINITY_MULTIPLIERS[affinity]

    # Calculate the final damage.
    damage = int(base_damage * multiplier)

    return damage, affinity


def roll_status_effect(element):
    # Get the element's status ailment and activation chance.
    status, chance = ELEMENT_EFFECTS[element]

    # Determine whether the status ailment activates.
    if random.randint(1, 100) <= chance:
        return status

    return None