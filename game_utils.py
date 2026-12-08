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

        ################################################
        # PLAYER PROGRESSION
        ################################################

        self.level = 1
        self.xp = 0
        self.elemental_bonus = 0

        self.battles_won = 0
        self.battles_fled = 0

        self.defeated_abyssal_king = False

        ################################################
        # MANA SYSTEM
        ################################################

        self.max_mana = 30
        self.mana = self.max_mana

        ################################################
        # HEALING SPELLS
        ################################################

        # Every player starts with the Heal spell.
        self.healing_spells = ["Heal"]

        # Regeneration effects.
        self.regeneration_turns = 0
        self.regeneration_amount = 0

        ################################################
        # ORIGINAL INVENTORY
        ################################################

        self.has_weighted_rock = False
        self.has_paper_armor = False
        self.has_sharpened_scissors = False
        self.has_crown = False

        ################################################
        # ELEMENTAL SKILLS
        ################################################

        self.skills = []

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

        self.status_effects = {}

        ################################################
        # CONSUMABLE INVENTORY
        ################################################

        self.items = {

            # Health recovery.
            "Health Potion": 0,
            "Greater Health Potion": 0,
            "Elixir": 0,

            # Mana recovery.
            "Mana Potion": 0,
            "Greater Mana Potion": 0,
            "Mana Elixir": 0,

            # Combined recovery.
            "Spirit Water": 0,
            "Sacred Elixir": 0,
            "Divine Elixir": 0,

            # Status recovery.
            "Antidote": 0,
            "Blessed Water": 0,

            # Offensive combat items.
            "Fire Bomb": 0,
            "Ice Bomb": 0,
            "Thunder Bomb": 0,
            "Sleep Powder": 0,
            "Confusion Powder": 0
        }

        # Elemental protective equipment.
        self.equipment = []

    ####################################################
    # ORIGINAL PLAYER METHODS
    ####################################################

    def take_damage(self, dmg: int):

        self.health = max(
            0,
            self.health - max(0, dmg)
        )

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

    ####################################################
    # HEALTH RECOVERY
    ####################################################

    def heal(self, amount: int):

        if amount > 0:

            self.health = min(
                self.max_health,
                self.health + amount
            )

    ####################################################
    # MANA RECOVERY
    ####################################################

    def refill_mana(self):

        self.mana = self.max_mana

    def update_max_mana(self, bonus: int):

        self.max_mana += bonus

    def restore_mp(self, amount: int):

        if amount > 0:

            self.mana = min(
                self.max_mana,
                self.mana + amount
            )

    ####################################################
    # HEALING SPELL METHODS
    ####################################################

    def learn_healing_spell(self, spell: str):

        if spell not in self.healing_spells:

            self.healing_spells.append(spell)

            return True

        return False

    def clear_regeneration(self):

        self.regeneration_turns = 0

        self.regeneration_amount = 0

    ####################################################
    # ELEMENTAL METHODS
    ####################################################

    def learn_skill(self, skill: str):

        if skill not in self.skills:

            self.skills.append(skill)

            return True

        return False

    def set_affinity(self, element: str, affinity: str):

        if element != "Almighty":

            if element in self.affinities:

                if affinity in [
                    "weak",
                    "normal",
                    "resist",
                    "null",
                    "reflect"
                ]:

                    self.affinities[element] = affinity

    ####################################################
    # INVENTORY METHODS
    ####################################################

    def add_item(self, item: str, quantity: int = 1):

        if quantity <= 0:

            return

        if item in self.items:

            self.items[item] += quantity

        else:

            self.items[item] = quantity

    def remove_item(self, item: str):

        if self.items.get(item, 0) > 0:

            self.items[item] -= 1

            return True

        return False

    def add_equipment(self, equipment: str):

        if equipment not in self.equipment:

            self.equipment.append(equipment)

            return True

        return False

    ####################################################
    # PROGRESSION METHODS
    ####################################################

    def record_victory(self, enemy_name: str):

        self.battles_won += 1

        if enemy_name == "Abyssal King":

            self.defeated_abyssal_king = True

    def record_escape(self):

        self.battles_fled += 1

    def can_purchase_crown(self):

        return (
            self.level >= 7
            and self.defeated_abyssal_king
            and self.money >= 75
        )


########################################################
# ENEMY CLASS
########################################################

class Enemy:
    def __init__(
            self,
            name: str,
            health: int,
            min_damage: int,
            max_damage: int):

        self.name = name
        self.health = health
        self.max_health = health

        self.min_damage = min_damage
        self.max_damage = max_damage

        ################################################
        # ENEMY PROGRESSION
        ################################################

        self.level = 1
        self.xp_reward = 0
        self.is_boss = False

        ################################################
        # ELEMENTAL ATTRIBUTES
        ################################################

        self.skills = []
        self.affinities = {}
        self.status_effects = {}

    ####################################################
    # ENEMY METHODS
    ####################################################

    def rps_choice(self):

        return random.randint(1, 3)

    def take_damage(self, dmg: int):

        self.health = max(
            0,
            self.health - max(0, dmg)
        )

    def heal(self, amount: int):

        if amount > 0:

            self.health = min(
                self.max_health,
                self.health + amount
            )