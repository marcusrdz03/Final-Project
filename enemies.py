import random
from game_utils import Enemy


# Enemy statistics, elemental skills, and affinities.
ENEMY_TYPES = [
    {
        "name": "Inferno Demon",
        "health": 22,
        "min_damage": 2,
        "max_damage": 5,
        "skills": ["Fire", "Dark"],
        "affinities": {
            "Ice": "weak",
            "Earth": "resist",
            "Fire": "null"
        }
    },
    {
        "name": "Frost Knight",
        "health": 20,
        "min_damage": 2,
        "max_damage": 4,
        "skills": ["Ice", "Wind"],
        "affinities": {
            "Fire": "weak",
            "Wind": "resist",
            "Ice": "null"
        }
    },
    {
        "name": "Thunder Wraith",
        "health": 18,
        "min_damage": 2,
        "max_damage": 5,
        "skills": ["Lightning", "Wind"],
        "affinities": {
            "Earth": "weak",
            "Fire": "resist",
            "Lightning": "null"
        }
    },
    {
        "name": "Storm Harpy",
        "health": 16,
        "min_damage": 1,
        "max_damage": 4,
        "skills": ["Wind", "Lightning"],
        "affinities": {
            "Lightning": "weak",
            "Ice": "resist",
            "Wind": "null"
        }
    },
    {
        "name": "Ancient Golem",
        "health": 28,
        "min_damage": 2,
        "max_damage": 5,
        "skills": ["Earth", "Fire"],
        "affinities": {
            "Wind": "weak",
            "Fire": "resist",
            "Earth": "null"
        }
    },
    {
        "name": "Celestial Guardian",
        "health": 25,
        "min_damage": 2,
        "max_damage": 5,
        "skills": ["Light", "Ice"],
        "affinities": {
            "Dark": "weak",
            "Lightning": "resist",
            "Light": "null"
        }
    },
    {
        "name": "Shadow Reaper",
        "health": 24,
        "min_damage": 3,
        "max_damage": 6,
        "skills": ["Dark", "Fire"],
        "affinities": {
            "Light": "weak",
            "Ice": "resist",
            "Dark": "null",
            "Fire": "reflect"
        }
    },
    {
        "name": "Abyssal King",
        "health": 35,
        "min_damage": 3,
        "max_damage": 7,
        "skills": ["Dark", "Almighty"],
        "affinities": {
            "Earth": "resist",
            "Ice": "resist",
            "Dark": "null",
            "Light": "reflect"
        }
    }
]


def create_enemy():
    # Randomly select an enemy type.
    enemy_data = random.choice(ENEMY_TYPES)

    # Create the enemy using the original Enemy class.
    enemy = Enemy(
        name=enemy_data["name"],
        health=enemy_data["health"],
        min_damage=enemy_data["min_damage"],
        max_damage=enemy_data["max_damage"]
    )

    # Add elemental combat attributes.
    enemy.max_health = enemy_data["health"]
    enemy.skills = enemy_data["skills"].copy()
    enemy.affinities = enemy_data["affinities"].copy()

    # Store active status ailments.
    enemy.status_effects = {}

    return enemy