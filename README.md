# IS 2053 Final Project

# Rock, Paper, Scissors Adventure: Elemental RPG

## Project Overview

Rock, Paper, Scissors Adventure is a turn-based Python role-playing
game developed as part of our IS 2053 final group project.

Our group completed the original game requirements and expanded
the game through an elemental RPG bounty. The expanded version
introduces elemental combat, character progression, status
ailments, mana management, healing magic, gambling, equipment,
and a final boss.

The player's ultimate objective is to defeat the Abyssal King
and obtain the Crown of the Three Hands.

---

## How to Run the Game

### Requirements

- Python 3.10 or newer
- A terminal or command prompt
- No external Python packages required

### Launch the Game

Open a terminal in the project directory and run:

```bash
python3 game.py
```

On Windows, you may also use:

```bash
python game.py
```

---

## Project Versions

The original completed game has been preserved separately
from the expanded bounty version.

| Version | Description |
|---|---|
| core-game-v1 | Completed original game before bounty development |
| elemental-bounty | Expanded elemental RPG version |
| main | Primary project branch |

To access the original completed game:

```bash
git checkout core-game-v1
```

To access the expanded RPG:

```bash
git switch elemental-bounty
```

---

## Original Game Requirements

The original game allows players to:

- Create a character.
- Generate and reroll randomized starting statistics.
- View character statistics and inventory.
- Visit the store and purchase upgrades.
- Visit the inn and restore health.
- Fight enemies using Rock, Paper, Scissors.
- Earn gold from battle victories.
- Purchase the Crown of the Three Hands.
- Complete the adventure.

These core requirements were implemented before development
of the bounty features.

---

# Bounty Features

## 1. Character Creation

Players begin their adventure by entering a valid name,
generating randomized statistics, and selecting an elemental
power.

| Attribute | Starting Value |
|---|---|
| Level | 1 |
| Experience | 0 XP |
| Health | 20-25 HP |
| Mana | 30 MP |
| Gold | 0-10 |
| Minimum Physical Damage | 1-3 |
| Maximum Physical Damage | 8-12 |
| Elemental Skills | One starting element |
| Healing Magic | Heal |

The original wizard reroll system remains available.
Each reroll consumes one remaining letter from the
player's name.

---

## 2. Elemental Combat

The game includes eight elemental attack types.

| Element | Base Power | MP Cost | Status Effect | Chance |
|---|---:|---:|---|---:|
| Fire | 10 | 4 | Burn | 25% |
| Ice | 9 | 4 | Freeze | 20% |
| Lightning | 10 | 5 | Shock | 25% |
| Wind | 8 | 3 | Confusion | 20% |
| Earth | 12 | 6 | Stun | 20% |
| Light | 10 | 6 | Sleep | 15% |
| Dark | 11 | 6 | Anxiety | 25% |
| Almighty | 9 | 8 | None | 0% |

Players select one of the seven standard elements during
character creation.

Almighty must be purchased from the store for 25 gold.
It bypasses elemental affinities.

Additional elemental skills can be purchased throughout
the adventure.

### Elemental Affinities

Enemies and players can have different elemental defenses.

| Affinity | Effect |
|---|---|
| Weak | Receives 200% damage |
| Normal | Receives 100% damage |
| Resist | Receives 50% damage |
| Null | Receives no damage |
| Reflect | Returns damage to the attacker |

Reflected elemental attacks may also inflict their
associated status ailment on the original attacker.

Nullified player attacks have a chance to cause the loss
of an inventory item or a small amount of gold.

---

## 3. Physical Combat and Mana

The original Rock, Paper, Scissors mechanic remains part
of the expanded combat system.

Physical attacks do not consume mana.

Winning a physical RPS round restores up to 3 MP,
encouraging players to alternate between physical and
elemental attacks.

Elemental attacks and healing spells consume mana.

Mana can be recovered through:

- Successful physical attacks.
- Recovery items.
- Inn services.
- Leveling up.

---

## 4. Status Ailments

Seven status ailments introduce additional combat strategy.

| Ailment | Effect | Duration |
|---|---|---:|
| Burn | Deals 2 damage per turn | 3 turns |
| Freeze | Prevents actions | 1 turn |
| Shock | 50% chance of preventing actions | 2 turns |
| Confusion | May cause self-directed attacks | 2 turns |
| Stun | Prevents actions | 1 turn |
| Sleep | Prevents actions until expiration or damage | 2 turns |
| Anxiety | Reduces outgoing damage by 50% | 3 turns |

Status ailments may affect the outcome of battles and
the player's ability to escape.

Ailments can be removed through healing magic,
recovery items, or paid inn services.

---

## 5. Character Progression

Players earn experience points by defeating enemies.

The maximum character level is 10.

| Level | Total XP Required |
|---|---:|
| 1 | 0 |
| 2 | 100 |
| 3 | 250 |
| 4 | 450 |
| 5 | 700 |
| 6 | 1000 |
| 7 | 1350 |
| 8 | 1750 |
| 9 | 2200 |
| 10 | 2700 |

Each level increases the player's statistics:

- Maximum HP increases by 5.
- Maximum MP increases by 5.
- Minimum physical damage increases by 1.
- Maximum physical damage increases by 2.
- Elemental damage increases by 1.
- HP and MP are fully restored.

Higher levels unlock additional enemies and healing spells.

---

## 6. Enemy Variety and Scaling

The expanded game includes 20 unique enemies.

Each enemy has its own statistics, elemental skills,
affinities, experience rewards, escape modifiers,
and ASCII artwork.

| Unlock Level | Enemies |
|---|---|
| 1 | Flame Slime, Frost Knight, Storm Harpy, Forest Imp |
| 2 | Inferno Demon, Thunder Wraith, Venom Spider |
| 3 | Ancient Golem, Phantom Samurai, Crystal Serpent |
| 4 | Celestial Guardian, Volcanic Titan |
| 5 | Shadow Reaper, Thunder Dragon, Fallen Angel |
| 6 | Frost Leviathan, Chaos Sorcerer, Void Behemoth |
| 7 | Seraph of Judgment, Abyssal King |

Enemy levels and statistics scale relative to player
progression.

Encounters display color-coded difficulty classifications:

- Trivial
- Easy
- Equal Level
- Challenging
- Dangerous
- Boss Encounter

This allows players to evaluate the difficulty of an
encounter before deciding whether to fight.

---

## 7. Healing and Support Magic

Players begin with the basic Heal spell.

More advanced spells become available as the player
reaches higher levels.

| Spell | Required Level | MP Cost | Price | Effect |
|---|---:|---:|---:|---|
| Heal | 1 | 5 | Free at start | Restore 15 HP |
| Cleanse | 2 | 6 | 8 | Remove ailments |
| Greater Heal | 3 | 10 | 12 | Restore 30 HP |
| Regeneration | 4 | 8 | 15 | Restore 5 HP for 4 turns |
| Divine Healing | 6 | 20 | 25 | Fully restore HP |
| Salvation | 8 | 25 | 40 | Restore HP and remove ailments |

Healing spells can be used during combat.

Most healing spells can also be used in town.
Regeneration is restricted to combat because it
requires battle turns.

---

## 8. Consumable Items

The store includes eleven recovery items.

| Item | Price | Effect |
|---|---:|---|
| Health Potion | 3 | Restore 10 HP |
| Greater Health Potion | 7 | Restore 25 HP |
| Elixir | 15 | Fully restore HP |
| Antidote | 2 | Remove all ailments |
| Blessed Water | 5 | Restore 15 HP and remove ailments |
| Mana Potion | 5 | Restore 15 MP |
| Greater Mana Potion | 10 | Restore 35 MP |
| Mana Elixir | 18 | Fully restore MP |
| Spirit Water | 8 | Restore 15 HP and 15 MP |
| Sacred Elixir | 18 | Restore 30 HP and 30 MP |
| Divine Elixir | 25 | Fully restore HP and MP and remove ailments |

Recovery items can be used during combat or in town.

Items are not consumed when their recovery effects
are unnecessary.

### Offensive Items

| Item | Price | Effect |
|---|---:|---|
| Fire Bomb | 4 | 12 base Fire damage |
| Ice Bomb | 4 | 12 base Ice damage |
| Thunder Bomb | 4 | 12 base Lightning damage |
| Sleep Powder | 5 | Inflicts Sleep |
| Confusion Powder | 5 | Inflicts Confusion |

Offensive items can be used without consuming mana.

---

## 9. Protective Equipment

Players can purchase equipment that modifies their
elemental affinities.

| Equipment | Price | Protection |
|---|---:|---|
| Flame Guard | 8 | Resist Fire |
| Frost Guard | 8 | Resist Ice |
| Thunder Guard | 8 | Resist Lightning |
| Wind Guard | 8 | Resist Wind |
| Earth Guard | 8 | Resist Earth |
| Holy Charm | 12 | Null Dark |
| Shadow Charm | 12 | Null Light |
| Mirror Shield | 20 | Reflect Fire and Ice |

Protective equipment applies permanent elemental
defenses.

Weaker equipment cannot replace a stronger existing
affinity.

The original Weighted Rock, Paper Armor, and
Sharpened Scissors upgrades also remain available.

---

## 10. Gambling and Debt

After winning a battle, players have a chance to
encounter a gambler offering a double-or-nothing
challenge.

The player can accept or decline the challenge.

The challenge uses Rock, Paper, Scissors.

Winning grants additional gold, while losing removes
gold and may place the player into debt.

Negative gold balances are supported.

Future battle rewards automatically reduce the
player's outstanding debt.

Gambling is optional and introduces a risk-versus-reward
mechanic into the game's economy.

---

## 11. Escape Mechanics

Players may leave an encounter before combat begins.

Once combat starts, escape is no longer guaranteed.

The probability of escaping depends on:

- Relative player and enemy levels.
- Enemy-specific escape modifiers.
- Active status ailments.

Certain ailments may reduce the probability of
escaping or prevent the player from acting entirely.

A failed escape attempt consumes the player's turn.

---

## 12. Expanded Inn Services

The inn provides three paid recovery services.

Prices increase according to the player's level.

| Level | Standard Rest | Purification | Deluxe Rest |
|---|---:|---:|---:|
| 1-3 | 3 | 2 | 4 |
| 4-6 | 5 | 3 | 7 |
| 7-9 | 7 | 4 | 10 |
| 10 | 10 | 5 | 14 |

### Standard Rest

Fully restores HP and MP.

### Purification

Removes all active status ailments.

### Deluxe Rest

Fully restores HP and MP and removes all ailments.

Players must have enough gold to purchase the
selected service.

---

## 13. Expanded Town

The town serves as the central hub of the adventure.

Players can access the original store, battlefield,
and inn options.

Additional keyboard shortcuts include:

| Input | Action |
|---|---|
| I | Use recovery items |
| M | Cast healing magic |
| S | View complete character statistics |
| Q | View main quest progress |

The town displays:

- Player name and level.
- Current HP and MP.
- Experience progress.
- Gold and outstanding debt.
- Physical and elemental damage.
- Learned skills.
- Equipment and inventory.
- Elemental affinities.
- Active status ailments.
- Battle victories and escapes.
- Main quest progression.

---

## 14. Final Boss and Victory Requirements

The Abyssal King becomes available at Level 7.

Unlike ordinary enemies, the Abyssal King is a
powerful boss with stronger attacks, elemental
defenses, and additional rewards.

To complete the expanded adventure, the player must:

1. Reach Level 7 or higher.
2. Defeat the Abyssal King.
3. Obtain at least 75 gold.
4. Purchase the Crown of the Three Hands.

The town quest tracker displays progress toward
each requirement.

Defeating the boss alone does not complete the game.
The player must still purchase the Crown.

---

## 15. Visual Enhancements

The game includes terminal-based visual improvements:

- Colored elemental attacks.
- Color-coded enemy difficulty.
- Unique enemy ASCII artwork.
- Health bars.
- Mana bars.
- Experience bars.
- Town, shop, and inn artwork.
- Victory and defeat screens.
- Level-up announcements.
- Boss announcements.
- Character creation screens.

These enhancements were implemented using Python
strings and ANSI terminal escape codes.

---

# Project Files

```text
Final-Project/
|
|-- game.py
|-- game_utils.py
|-- constants.py
|-- text.py
|
|-- greet.py
|-- town.py
|-- store.py
|-- inn.py
|-- battle_ground.py
|
|-- elements.py
|-- ailments.py
|-- enemies.py
|-- enemy_art.py
|-- escape.py
|-- gamble.py
|-- progression.py
|-- healing.py
|
|-- README.md
```

## Module Responsibilities

| File | Responsibility |
|---|---|
| game.py | Main game loop |
| game_utils.py | Player and Enemy classes |
| constants.py | Original shared game constants |
| text.py | Original menus and messages |
| greet.py | Character creation and introduction |
| town.py | Town navigation and character management |
| store.py | Equipment, skills, and item purchases |
| inn.py | Health, mana, and ailment recovery |
| battle_ground.py | Main combat system |
| elements.py | Elemental damage and affinities |
| ailments.py | Status ailment mechanics |
| enemies.py | Enemy database and scaling |
| enemy_art.py | Enemy artwork and difficulty displays |
| escape.py | Escape probability calculations |
| gamble.py | Double-or-nothing gambling |
| progression.py | Experience and leveling |
| healing.py | Healing spells, mana, and recovery items |

---

# Programming Concepts

This project demonstrates programming concepts
covered throughout IS 2053, including:

- Variables and data types.
- Conditional statements.
- Loops.
- Input validation.
- Functions and return values.
- Type hints.
- Lists and dictionaries.
- Random number generation.
- Imports and custom modules.
- Classes and objects.
- Object attributes and methods.
- Modular program design.
- Git version control.
- Collaborative software development.

---

# Development and Version Control

The project was developed collaboratively through
a shared GitHub repository.

The original game was completed before the expanded
bounty features were implemented.

A Git tag named `core-game-v1` preserves the completed
original game.

The `elemental-bounty` branch was created to develop
the expanded RPG without overwriting the original
completed version.

The expanded bounty required additional Player and
Enemy attributes in `game_utils.py`, while retaining
the existing class constructors and original game
flow.

---

# Testing

The original and expanded games should be tested
across multiple gameplay paths, including:

- Character name validation.
- Invalid menu inputs.
- Stat rerolls.
- Elemental selection.
- Physical and elemental combat.
- Elemental weaknesses and resistances.
- Nullification and reflection.
- Status ailments.
- Mana consumption and recovery.
- Healing spells and recovery items.
- Experience and leveling.
- Enemy scaling.
- Equipment purchases.
- Duplicate purchase prevention.
- Insufficient gold.
- Gambling and debt.
- Escape attempts.
- Inn recovery and level-based pricing.
- Final boss encounters.
- Crown purchase restrictions.
- Game completion.

---

# Original Assignment Instructions

The original IS 2053 assignment required our group
to complete the following student implementation
files:

- greet.py
- town.py
- store.py
- inn.py
- battle_ground.py

The starter project provided:

- game.py
- game_utils.py
- constants.py
- text.py

The original assignment emphasized preserving
provided function names and parameters, meaningful
individual contributions, Git commits, teamwork,
and testing.

The completed core-game version is preserved under
the `core-game-v1` tag for evaluation of the original
assignment requirements.

---

# Conclusion

Our project expands a traditional Rock, Paper,
Scissors game into a turn-based role-playing
adventure.

By combining elemental combat, character progression,
resource management, gambling, recovery systems,
and enemy scaling, the game provides additional
strategic decisions beyond the original requirements.

**Defeat the Abyssal King.**

**Obtain the Crown of the Three Hands.**

**Become a legendary adventurer.**