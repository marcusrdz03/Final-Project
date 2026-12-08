import random

from game_utils import Enemy


#######################################################
# ENEMY DATABASE
#######################################################

ENEMY_TYPES = [
    {
        "name": "Flame Slime",
        "health": 14,
        "min_damage": 1,
        "max_damage": 3,
        "min_level": 1,
        "xp_reward": 35,
        "is_boss": False,
        "escape_modifier": 10,
        "skills": ["Fire"],
        "affinities": {
            "Ice": "weak",
            "Fire": "null"
        }
    },
    {
        "name": "Frost Knight",
        "health": 20,
        "min_damage": 2,
        "max_damage": 4,
        "min_level": 1,
        "xp_reward": 45,
        "is_boss": False,
        "escape_modifier": 0,
        "skills": ["Ice", "Wind"],
        "affinities": {
            "Fire": "weak",
            "Wind": "resist",
            "Ice": "null"
        }
    },
    {
        "name": "Storm Harpy",
        "health": 16,
        "min_damage": 1,
        "max_damage": 4,
        "min_level": 1,
        "xp_reward": 40,
        "is_boss": False,
        "escape_modifier": -15,
        "skills": ["Wind", "Lightning"],
        "affinities": {
            "Lightning": "weak",
            "Ice": "resist",
            "Wind": "null"
        }
    },
    {
        "name": "Forest Imp",
        "health": 18,
        "min_damage": 1,
        "max_damage": 4,
        "min_level": 1,
        "xp_reward": 40,
        "is_boss": False,
        "escape_modifier": -5,
        "skills": ["Earth", "Wind"],
        "affinities": {
            "Fire": "weak",
            "Earth": "resist",
            "Wind": "resist"
        }
    },
    {
        "name": "Inferno Demon",
        "health": 22,
        "min_damage": 2,
        "max_damage": 5,
        "min_level": 2,
        "xp_reward": 55,
        "is_boss": False,
        "escape_modifier": 0,
        "skills": ["Fire", "Dark"],
        "affinities": {
            "Ice": "weak",
            "Earth": "resist",
            "Fire": "null"
        }
    },
    {
        "name": "Thunder Wraith",
        "health": 18,
        "min_damage": 2,
        "max_damage": 5,
        "min_level": 2,
        "xp_reward": 60,
        "is_boss": False,
        "escape_modifier": -10,
        "skills": ["Lightning", "Wind"],
        "affinities": {
            "Earth": "weak",
            "Fire": "resist",
            "Lightning": "null"
        }
    },
    {
        "name": "Venom Spider",
        "health": 21,
        "min_damage": 2,
        "max_damage": 5,
        "min_level": 2,
        "xp_reward": 55,
        "is_boss": False,
        "escape_modifier": -15,
        "skills": ["Dark", "Earth"],
        "affinities": {
            "Fire": "weak",
            "Dark": "resist",
            "Earth": "resist"
        }
    },
    {
        "name": "Ancient Golem",
        "health": 28,
        "min_damage": 2,
        "max_damage": 5,
        "min_level": 3,
        "xp_reward": 80,
        "is_boss": False,
        "escape_modifier": 15,
        "skills": ["Earth", "Fire"],
        "affinities": {
            "Wind": "weak",
            "Fire": "resist",
            "Earth": "null"
        }
    },
    {
        "name": "Phantom Samurai",
        "health": 26,
        "min_damage": 3,
        "max_damage": 6,
        "min_level": 3,
        "xp_reward": 85,
        "is_boss": False,
        "escape_modifier": -15,
        "skills": ["Wind", "Dark"],
        "affinities": {
            "Light": "weak",
            "Wind": "resist",
            "Dark": "null"
        }
    },
    {
        "name": "Crystal Serpent",
        "health": 25,
        "min_damage": 2,
        "max_damage": 6,
        "min_level": 3,
        "xp_reward": 80,
        "is_boss": False,
        "escape_modifier": -10,
        "skills": ["Ice", "Light"],
        "affinities": {
            "Earth": "weak",
            "Ice": "null",
            "Light": "reflect"
        }
    },
    {
        "name": "Celestial Guardian",
        "health": 25,
        "min_damage": 2,
        "max_damage": 5,
        "min_level": 4,
        "xp_reward": 100,
        "is_boss": False,
        "escape_modifier": 0,
        "skills": ["Light", "Ice"],
        "affinities": {
            "Dark": "weak",
            "Lightning": "resist",
            "Light": "null"
        }
    },
    {
        "name": "Volcanic Titan",
        "health": 35,
        "min_damage": 4,
        "max_damage": 7,
        "min_level": 4,
        "xp_reward": 110,
        "is_boss": False,
        "escape_modifier": 10,
        "skills": ["Fire", "Earth"],
        "affinities": {
            "Ice": "weak",
            "Earth": "resist",
            "Fire": "reflect"
        }
    },
    {
        "name": "Shadow Reaper",
        "health": 30,
        "min_damage": 3,
        "max_damage": 6,
        "min_level": 5,
        "xp_reward": 125,
        "is_boss": False,
        "escape_modifier": -20,
        "skills": ["Dark", "Fire"],
        "affinities": {
            "Light": "weak",
            "Ice": "resist",
            "Dark": "null",
            "Fire": "reflect"
        }
    },
    {
        "name": "Thunder Dragon",
        "health": 38,
        "min_damage": 4,
        "max_damage": 8,
        "min_level": 5,
        "xp_reward": 140,
        "is_boss": False,
        "escape_modifier": -20,
        "skills": ["Lightning", "Wind"],
        "affinities": {
            "Earth": "weak",
            "Wind": "resist",
            "Lightning": "reflect"
        }
    },
    {
        "name": "Fallen Angel",
        "health": 34,
        "min_damage": 4,
        "max_damage": 7,
        "min_level": 5,
        "xp_reward": 135,
        "is_boss": False,
        "escape_modifier": -10,
        "skills": ["Light", "Dark"],
        "affinities": {
            "Lightning": "weak",
            "Light": "null",
            "Dark": "reflect"
        }
    },
    {
        "name": "Frost Leviathan",
        "health": 42,
        "min_damage": 5,
        "max_damage": 9,
        "min_level": 6,
        "xp_reward": 160,
        "is_boss": False,
        "escape_modifier": -10,
        "skills": ["Ice", "Wind"],
        "affinities": {
            "Fire": "weak",
            "Wind": "resist",
            "Ice": "reflect"
        }
    },
    {
        "name": "Chaos Sorcerer",
        "health": 36,
        "min_damage": 4,
        "max_damage": 8,
        "min_level": 6,
        "xp_reward": 155,
        "is_boss": False,
        "escape_modifier": -20,
        "skills": ["Fire", "Lightning", "Dark"],
        "affinities": {
            "Light": "weak",
            "Fire": "resist",
            "Lightning": "resist",
            "Dark": "null"
        }
    },
    {
        "name": "Void Behemoth",
        "health": 45,
        "min_damage": 5,
        "max_damage": 10,
        "min_level": 6,
        "xp_reward": 175,
        "is_boss": False,
        "escape_modifier": 5,
        "skills": ["Dark", "Almighty"],
        "affinities": {
            "Earth": "weak",
            "Ice": "resist",
            "Dark": "reflect",
            "Light": "null"
        }
    },
    {
        "name": "Seraph of Judgment",
        "health": 48,
        "min_damage": 5,
        "max_damage": 10,
        "min_level": 7,
        "xp_reward": 185,
        "is_boss": False,
        "escape_modifier": -25,
        "skills": ["Light", "Almighty"],
        "affinities": {
            "Dark": "weak",
            "Fire": "resist",
            "Ice": "resist",
            "Light": "reflect"
        }
    },
    {
        "name": "Abyssal King",
        "health": 60,
        "min_damage": 6,
        "max_damage": 12,
        "min_level": 7,
        "xp_reward": 200,
        "is_boss": True,
        "escape_modifier": -30,
        "skills": ["Dark", "Almighty"],
        "affinities": {
            "Earth": "resist",
            "Ice": "resist",
            "Dark": "null",
            "Light": "reflect"
        }
    }
]


#######################################################
# ENEMY AVAILABILITY
#######################################################

def get_available_enemies(player_level):

    return [
        data for data in ENEMY_TYPES
        if player_level >= data["min_level"]
    ]


#######################################################
# ENEMY LEVEL SCALING
#######################################################

def calculate_enemy_level(player_level, enemy_data):

    if enemy_data["is_boss"]:

        enemy_level = player_level + random.randint(0, 2)

    else:

        # Equal-level encounters are more common.
        offset = random.choices(
            [-2, -1, 0, 1, 2],
            weights=[10, 20, 40, 20, 10],
            k=1
        )[0]

        enemy_level = player_level + offset

    enemy_level = max(
        enemy_data["min_level"],
        enemy_level
    )

    return min(10, enemy_level)


#######################################################
# CREATE ENEMY
#######################################################

def create_enemy(player=None):

    if player is None:
        player_level = 1
    else:
        player_level = player.level

    available_enemies = get_available_enemies(
        player_level
    )

    boss_available = (
        player is not None
        and player_level >= 7
        and not player.defeated_abyssal_king
    )

    # Final boss encounter.
    if boss_available and random.randint(1, 100) <= 25:

        enemy_data = next(
            data for data in available_enemies
            if data["is_boss"]
        )

    else:

        regular_enemies = [
            data for data in available_enemies
            if not data["is_boss"]
        ]

        enemy_data = random.choice(regular_enemies)

    enemy_level = calculate_enemy_level(
        player_level,
        enemy_data
    )

    level_difference = (
        enemy_level - enemy_data["min_level"]
    )

    # Scale enemy statistics.
    health = (
        enemy_data["health"]
        + level_difference * 4
    )

    min_damage = (
        enemy_data["min_damage"]
        + level_difference
    )

    max_damage = (
        enemy_data["max_damage"]
        + level_difference
    )

    xp_reward = (
        enemy_data["xp_reward"]
        + level_difference * 15
    )

    # Create the enemy.
    enemy = Enemy(
        name=enemy_data["name"],
        health=health,
        min_damage=min_damage,
        max_damage=max_damage
    )

    enemy.level = enemy_level
    enemy.xp_reward = xp_reward
    enemy.is_boss = enemy_data["is_boss"]

    enemy.escape_modifier = (
        enemy_data["escape_modifier"]
    )

    enemy.skills = enemy_data["skills"].copy()
    enemy.affinities = enemy_data["affinities"].copy()
    enemy.status_effects = {}

    return enemy