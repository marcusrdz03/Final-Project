import random


# Number of turns each status ailment lasts.
STATUS_DURATIONS = {
    "Burn": 3,
    "Freeze": 1,
    "Shock": 2,
    "Confusion": 2,
    "Stun": 1,
    "Sleep": 2,
    "Anxiety": 3
}


def apply_status(character, status):
    # Ignore attacks that do not cause an ailment.
    if status is None:
        return

    # Create a status dictionary if one does not exist.
    if not hasattr(character, "status_effects"):
        character.status_effects = {}

    # Apply the ailment and its duration.
    character.status_effects[status] = STATUS_DURATIONS[status]

    print(f"{character.name} is afflicted with {status}!")


def process_status_effects(character):
    # Determine whether the character can attack.
    can_attack = True
    confused = False
    damage_multiplier = 1.0

    if not hasattr(character, "status_effects"):
        character.status_effects = {}

    expired_statuses = []

    for status in character.status_effects:

        if status == "Burn":
            character.health = max(0, character.health - 2)
            print(f"{character.name} takes 2 burn damage!")

        elif status == "Freeze":
            can_attack = False
            print(f"{character.name} is frozen!")

        elif status == "Shock":
            if random.randint(1, 100) <= 50:
                can_attack = False
                print(f"{character.name} is paralyzed by shock!")

        elif status == "Confusion":
            if random.randint(1, 100) <= 50:
                confused = True
                print(f"{character.name} is confused!")

        elif status == "Stun":
            can_attack = False
            print(f"{character.name} is stunned!")

        elif status == "Sleep":
            can_attack = False
            print(f"{character.name} is asleep!")

        elif status == "Anxiety":
            damage_multiplier = 0.5
            print(f"{character.name}'s damage is reduced by anxiety!")

        # Reduce the remaining duration.
        character.status_effects[status] -= 1

        # Mark expired ailments for removal.
        if character.status_effects[status] <= 0:
            expired_statuses.append(status)

    # Remove expired ailments.
    for status in expired_statuses:
        del character.status_effects[status]
        print(f"{character.name}'s {status} has worn off!")

    # Defeated characters cannot attack.
    if character.health <= 0:
        can_attack = False

    return can_attack, confused, damage_multiplier


def wake_from_sleep(character):
    # Direct damage wakes a sleeping character.
    if "Sleep" in getattr(character, "status_effects", {}):
        del character.status_effects["Sleep"]
        print(f"{character.name} woke up!")


def cure_status(character, status):
    # Remove a specific status ailment.
    if status in getattr(character, "status_effects", {}):
        del character.status_effects[status]
        print(f"{character.name} recovered from {status}!")
        return True

    return False


def cure_all_statuses(character):
    # Remove every active status ailment.
    character.status_effects = {}
    print(f"{character.name}'s status ailments have been cured!")