import random


class Player:
    def __init__(
            self,
            name: str,
            max_health: int,
            money: int,
            min_damage: int,
            max_damage: int):

        # Original player statistics.
        self.name = name
        self.max_health = max_health
        self.health = max_health
        self.min_damage = min_damage
        self.max_damage = max_damage
        self.money = money

        # Original inventory items.
        self.has_weighted_rock = False
        self.has_paper_armor = False
        self.has_sharpened_scissors = False
        self.has_crown = False

        # Elemental skills available to the player.
        self.skills = ["Fire", "Ice"]

        # Player elemental affinities.
        self.affinities = {
            "Fire": "normal",
            "Ice": "normal",
            "Lightning": "normal",
            "Wind": "normal",
            "Earth": "normal",
            "Light": "normal",
            "Dark": "normal",
            "Almighty": "normal"
        }

        # Active status ailments.
        self.status_effects = {}

        # Consumable inventory.
        self.items = {
            "Health Potion": 0,
            "Antidote": 0,
            "Fire Bomb": 0,
            "Ice Bomb": 0,
            "Thunder Bomb": 0,
            "Sleep Powder": 0,
            "Confusion Powder": 0
        }

        # Elemental protective equipment.
        self.equipment = []

    def take_damage(self, dmg: int):
        self.health -= dmg

    def refill_health(self):
        self.health = self.max_health

    def pay_gold(self, price: int):
        self.money -= price

    def update_min_dmg(self, bonus: int):
        self.min_damage += bonus

    def update_max_dmg(self, bonus: int):
        self.max_damage += bonus

    def update_max_health(self, bonus: int):
        self.max_health += bonus

    # Restore a specific amount of health.
    def heal(self, amount: int):
        self.health = min(
            self.max_health,
            self.health + amount
        )

    # Learn a new elemental skill.
    def learn_skill(self, skill: str):
        if skill not in self.skills:
            self.skills.append(skill)
            return True

        return False

    # Add a consumable item to the inventory.
    def add_item(self, item: str, quantity: int = 1):
        if quantity <= 0:
            return

        if item in self.items:
            self.items[item] += quantity
        else:
            self.items[item] = quantity

    # Remove a consumable item after use.
    def remove_item(self, item: str):
        if self.items.get(item, 0) > 0:
            self.items[item] -= 1
            return True

        return False

    # Change the player's affinity to an element.
    def set_affinity(self, element: str, affinity: str):
        if element != "Almighty":
            if element in self.affinities:
                if affinity in ["weak", "normal", "resist",
                                "null", "reflect"]:
                    self.affinities[element] = affinity

    # Add protective equipment.
    def add_equipment(self, equipment: str):
        if equipment not in self.equipment:
            self.equipment.append(equipment)
            return True

        return False


class Enemy:
    def __init__(
            self,
            name: str,
            health: int,
            min_damage: int,
            max_damage: int):

        # Original enemy statistics.
        self.name = name
        self.health = health
        self.min_damage = min_damage
        self.max_damage = max_damage

        # Maximum health for health bars and healing.
        self.max_health = health

        # Elemental attack skills.
        self.skills = []

        # Elemental weaknesses and resistances.
        self.affinities = {}

        # Active status ailments.
        self.status_effects = {}

    def rps_choice(self):
        return random.randint(1, 3)

    def take_damage(self, dmg: int):
        self.health -= dmg

    # Restore enemy health without exceeding maximum health.
    def heal(self, amount: int):
        self.health = min(
            self.max_health,
            self.health + amount
        )