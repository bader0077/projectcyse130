# The Lost Crown of Eldoria - Text-Based Adventure Game

A Python text adventure. The dragon Ignis stole the Crown of Eldoria, and you must get it back.

## How to Run
1. Install Python 3 (no extra libraries needed).
2. Open a terminal in this folder.
3. Run: `python adventure_game.py` (or `python3 adventure_game.py`)

Type the number of your choice and press Enter.

## Story Summary
- **Beginning:** You create a hero (Warrior, Mage, or Rogue) and start in Eldoria's Village Square.
- **Middle:** You explore the village, tavern, blacksmith, forest, and wizard tower, collect items, fight a goblin, and solve a riddle to get the Cave Key.
- **End:** You open the Dragon Cave and choose how to deal with Ignis. Your choices decide one of three endings (or Game Over).

## Locations (6)
1. Village Square
2. Tavern
3. Blacksmith
4. Dark Forest
5. Wizard Tower
6. Dragon Cave

## Characters
**Player attributes (3):** Health, Strength, Mana

| Class | Health | Strength | Mana |
|---|---|---|---|
| Warrior | 120 | 15 | 10 |
| Mage | 80 | 8 | 25 |
| Rogue | 100 | 11 | 15 |

**NPCs (5 friendly + 2 enemies):**
- Elder Mira (gives the quest and a Health Potion)
- Bram the tavern keeper (rumors and a bed to rest)
- Kade the hooded stranger (offers a shady deal)
- Hilda the blacksmith (gives a Sword or a Shield)
- Wizard Orin (riddle and Cave Key)
- Enemies: Goblin Scout and Ignis the Dragon

## Items
Health Potion, Healing Herb, Mana Potion, Iron Sword, Iron Shield, Cave Key, Moonstone Amulet, Smoke Bomb

## Challenges
- **Puzzle:** Wizard Orin's riddle (3 tries)
- **Obstacles:** Goblin Scout fight and the Dragon fight (random attacks, misses, Fireball)

## Endings
| Ending | How to get it |
|---|---|
| 1. The Dragon Slayer | Fight and defeat the dragon |
| 2. The Peacemaker | Take the Moonstone Amulet from Orin, then speak to the dragon |
| 3. The Greedy Thief | Accept Kade's deal (get the Smoke Bomb), then sneak in and steal the Crown |
| Game Over | Your health reaches 0 |

Note: Sneaking in without a Smoke Bomb, or speaking to the dragon without the Amulet, makes the dragon attack.

## Walkthrough Hints
- Talk to everyone: Elder Mira gives a potion and Hilda gives gear.
- Equip the Iron Sword or Shield from your inventory before the dragon.
- Strength 12 or more can scare Kade into giving you a potion.
- Bram's room restores health and mana (one time only).
- The riddle answer is a sound that repeats in the mountains.

## Functions Used (from the project instructions)
- `show_story()` prints story text
- `get_choice()` gets the player's choice
- `add_to_inventory()` and `use_item()` manage the inventory
- `fight()` handles combat with the `random` module
- `if / elif / else` creates the story branches

## Gameplay Tips

Choose Warrior for higher health and strength, Mage for higher mana, or Rogue for balanced stats. Talk to Elder Mira and Bram to learn more about your quest before exploring other locations.
