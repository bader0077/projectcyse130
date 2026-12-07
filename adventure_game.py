# The Lost Crown of Eldoria - a text-based adventure game
# Run it with: python adventure_game.py

import random

# ---------------------------------------------------------
# Global game data
# ---------------------------------------------------------
player = {}             # the player's name, class, and attributes
inventory = []          # list of item names the player is carrying
flags = {}              # keeps track of what has happened in the story
current_location = ""   # where the player is right now

# All places the player can visit
LOCATIONS = ["Village Square", "Tavern", "Blacksmith",
             "Dark Forest", "Wizard Tower", "Dragon Cave"]


def reset_game():
    # Set everything back to the starting values
    global player, inventory, flags, current_location
    player = {"name": "", "class": "", "health": 0, "max_health": 0,
              "strength": 0, "mana": 0, "max_mana": 0}
    inventory = []
    flags = {
        "elder_gift": False,        # Elder Mira gave a potion
        "hilda_gift": False,        # Hilda gave a piece of gear
        "goblin_defeated": False,   # the forest goblin was beaten
        "riddle_solved": False,     # Orin's riddle was solved
        "kade_deal": False,         # player accepted Kade's deal
        "kade_scared": False,       # player scared Kade already
        "rested": False,            # player used the tavern bed
        "cave_unlocked": False,     # the cave door is open
    }
    current_location = "Village Square"


# ---------------------------------------------------------
# Basic display and input functions
# ---------------------------------------------------------
def show_story(text):
    # Print a piece of the story with blank lines around it
    print()
    print(text)
    print()


def get_choice(options):
    # Show a numbered list and return the number the player picks
    for number, option in enumerate(options, 1):
        print(f"  {number}. {option}")
    while True:
        answer = input("> Your choice: ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(options):
            return int(answer)
        print(f"Please type a number from 1 to {len(options)}.")


def show_status():
    # Show location, attributes, and inventory
    print("-" * 60)
    print(f"Location: {current_location}")
    print(f"{player['name']} the {player['class']} | "
          f"Health: {player['health']}/{player['max_health']} | "
          f"Strength: {player['strength']} | "
          f"Mana: {player['mana']}/{player['max_mana']}")
    if len(inventory) > 0:
        print("Inventory: " + ", ".join(inventory))
    else:
        print("Inventory: (empty)")
    print("-" * 60)


def travel_menu():
    # Let the player pick a new place to go to
    show_story("Where would you like to go?")
    places = [name for name in LOCATIONS if name != current_location]
    choice = get_choice(places)
    return places[choice - 1]


# ---------------------------------------------------------
# Inventory functions
# ---------------------------------------------------------
def add_to_inventory(item):
    # Put an item in the inventory
    inventory.append(item)
    print(f"** You received: {item} **")


def use_item(item, special_ok=False):
    # Use an item and remove it from the inventory
    # Returns True if the item was used, False if not
    if item not in inventory:
        print(f"You do not have a {item}.")
        return False

    if item == "Health Potion":
        player["health"] = min(player["max_health"], player["health"] + 40)
        print("You drink the Health Potion and recover 40 health.")
    elif item == "Healing Herb":
        player["health"] = min(player["max_health"], player["health"] + 20)
        print("You eat the Healing Herb and recover 20 health.")
    elif item == "Mana Potion":
        player["mana"] = min(player["max_mana"], player["mana"] + 10)
        print("You drink the Mana Potion and recover 10 mana.")
    elif item == "Iron Sword":
        player["strength"] += 5
        print("You equip the Iron Sword. Strength +5!")
    elif item == "Iron Shield":
        player["max_health"] += 20
        player["health"] += 20
        print("You equip the Iron Shield. Max health +20!")
    elif item in ("Cave Key", "Moonstone Amulet", "Smoke Bomb"):
        # These items are only used at special moments in the story
        if not special_ok:
            print("That item is for a special moment. Save it!")
            return False
    else:
        print("Nothing happens.")
        return False

    inventory.remove(item)
    return True


def item_menu():
    # Let the player pick an item to use
    # Returns True if an item was used
    if len(inventory) == 0:
        print("Your inventory is empty.")
        return False
    options = list(inventory) + ["Cancel"]
    choice = get_choice(options)
    if choice == len(options):
        return False
    return use_item(options[choice - 1])


# ---------------------------------------------------------
# Character creation
# ---------------------------------------------------------
def create_character():
    show_story("Welcome, brave traveler! First, let us create your hero.")
    name = ""
    while name == "":
        name = input("What is your name? ").strip()
    player["name"] = name

    print("\nChoose your class:")
    choice = get_choice([
        "Warrior - high health and strength",
        "Mage - high mana, low health",
        "Rogue - a balance of everything",
    ])
    if choice == 1:
        player["class"] = "Warrior"
        player["max_health"] = 120
        player["strength"] = 15
        player["max_mana"] = 10
    elif choice == 2:
        player["class"] = "Mage"
        player["max_health"] = 80
        player["strength"] = 8
        player["max_mana"] = 25
    else:
        player["class"] = "Rogue"
        player["max_health"] = 100
        player["strength"] = 11
        player["max_mana"] = 15
    player["health"] = player["max_health"]
    player["mana"] = player["max_mana"]
    show_story(f"Good luck, {player['name']} the {player['class']}!")


# ---------------------------------------------------------
# Combat system
# ---------------------------------------------------------
def fight(enemy_name, enemy_health, enemy_min, enemy_max, can_run):
    # Turn-based fight. Returns "win", "lose", or "flee"
    show_story(f"A battle begins against {enemy_name}!")
    while True:
        print(f"{player['name']}: Health {player['health']}/{player['max_health']}"
              f", Mana {player['mana']}/{player['max_mana']}")
        print(f"{enemy_name}: Health {enemy_health}")
        options = ["Attack with your weapon",
                   "Cast Fireball (costs 5 mana)",
                   "Use an item"]
        if can_run:
            options.append("Run away")
        choice = get_choice(options)

        # Player's turn
        if choice == 1:
            if random.randint(1, 10) <= 2:      # 20% chance to miss
                print("You swing and miss!")
            else:
                damage = player["strength"] + random.randint(1, 6)
                enemy_health -= damage
                print(f"You hit {enemy_name} for {damage} damage!")
        elif choice == 2:
            if player["mana"] < 5:
                print("You do not have enough mana!")
                continue
            player["mana"] -= 5
            damage = 12 + random.randint(1, 6)
            enemy_health -= damage
            print(f"Your Fireball burns {enemy_name} for {damage} damage!")
        elif choice == 3:
            if not item_menu():
                continue
        else:
            if random.randint(1, 10) <= 7:      # 70% chance to escape
                print("You manage to run away!")
                return "flee"
            print("You could not get away!")

        # Check if the enemy was defeated
        if enemy_health <= 0:
            print(f"You defeated {enemy_name}!")
            return "win"

        # Enemy's turn
        if random.randint(1, 10) <= 2:          # 20% chance to miss
            print(f"{enemy_name} misses you!")
        else:
            damage = random.randint(enemy_min, enemy_max)
            player["health"] -= damage
            print(f"{enemy_name} hits you for {damage} damage!")
            if player["health"] <= 0:
                player["health"] = 0
                return "lose"
        print()


# ---------------------------------------------------------
# Locations
# ---------------------------------------------------------
def village_square():
    show_story("You stand in the Village Square of Eldoria. Cobblestone "
               "streets lead to the Tavern and the Blacksmith. Elder Mira "
               "waits beside the old fountain.")
    while True:
        show_status()
        choice = get_choice(["Talk to Elder Mira", "Use an item",
                             "Travel to another place"])
        if choice == 1:
            talk_to_elder()
        elif choice == 2:
            item_menu()
        else:
            return travel_menu()


def talk_to_elder():
    if not flags["elder_gift"]:
        show_story("Elder Mira: 'Please help us! Ignis the dragon stole our "
                   "Crown. Wizard Orin in the Wizard Tower keeps the key to "
                   "the Dragon Cave. Take this potion for the road.'")
        add_to_inventory("Health Potion")
        flags["elder_gift"] = True
    else:
        show_story("Elder Mira: 'Find Orin's key, then bring our Crown home. "
                   "The Blacksmith and the Tavern may help you.'")


def tavern():
    show_story("The Tavern is warm and noisy. Bram the tavern keeper cleans "
               "mugs behind the bar, and a hooded stranger sits in the corner.")
    while True:
        show_status()
        choice = get_choice(["Talk to Bram", "Talk to the hooded stranger",
                             "Use an item", "Travel to another place"])
        if choice == 1:
            talk_to_bram()
        elif choice == 2:
            talk_to_kade()
        elif choice == 3:
            item_menu()
        else:
            return travel_menu()


def talk_to_bram():
    show_story("Bram: 'Welcome! What can I do for you?'")
    choice = get_choice(["Ask for rumors",
                         "Rent a bed (restores health and mana)",
                         "Say goodbye"])
    if choice == 1:
        show_story("Bram: 'Wizard Orin loves riddles, especially ones about "
                   "sounds in the mountains. Also, watch out for goblins in "
                   "the Dark Forest.'")
    elif choice == 2:
        if flags["rested"]:
            show_story("Bram: 'Sorry, the beds are full tonight.'")
        else:
            player["health"] = player["max_health"]
            player["mana"] = player["max_mana"]
            flags["rested"] = True
            show_story("You sleep well. Health and mana fully restored!")


def talk_to_kade():
    show_story("Kade, the hooded stranger, whispers: 'Bring me the Dragon's "
               "Crown and I will make you rich. Forget the village.'")
    choice = get_choice([
        "Accept Kade's deal (he gives you a Smoke Bomb)",
        "Refuse the deal",
        "Scare Kade into giving you a gift (needs Strength 12 or more)",
        "Walk away",
    ])
    if choice == 1:
        if flags["kade_deal"]:
            show_story("Kade: 'We already have a deal, friend.'")
        else:
            flags["kade_deal"] = True
            show_story("Kade slides a small black ball across the table.")
            add_to_inventory("Smoke Bomb")
    elif choice == 2:
        show_story("Kade shrugs. 'Your loss, hero.'")
    elif choice == 3:
        if flags["kade_scared"]:
            show_story("Kade: 'I have nothing else to give you!'")
        elif player["strength"] >= 12:
            flags["kade_scared"] = True
            show_story("Kade gulps and hands you a potion. 'Take it, please!'")
            add_to_inventory("Health Potion")
        else:
            player["health"] = max(1, player["health"] - 5)
            show_story("Kade laughs and shoves you. You are not strong "
                       "enough! You lose 5 health.")


def blacksmith():
    show_story("Heat rolls out of the Blacksmith's shop. Hilda the "
               "blacksmith hammers a glowing blade.")
    while True:
        show_status()
        choice = get_choice(["Talk to Hilda", "Use an item",
                             "Travel to another place"])
        if choice == 1:
            talk_to_hilda()
        elif choice == 2:
            item_menu()
        else:
            return travel_menu()


def talk_to_hilda():
    if flags["hilda_gift"]:
        show_story("Hilda: 'Good luck against that dragon!'")
        return
    show_story("Hilda: 'The dragon is dangerous. I can give you one piece "
               "of gear. Choose wisely.'")
    choice = get_choice(["Iron Sword (+5 strength when equipped)",
                         "Iron Shield (+20 max health when equipped)"])
    if choice == 1:
        add_to_inventory("Iron Sword")
    else:
        add_to_inventory("Iron Shield")
    flags["hilda_gift"] = True
    print("Tip: use the item from your inventory to equip it.")


def dark_forest():
    show_story("You enter the Dark Forest. Twisted trees block out the sun.")
    if not flags["goblin_defeated"]:
        show_story("A Goblin Scout jumps out from behind a tree!")
        result = fight("Goblin Scout", 30, 4, 9, True)
        if result == "lose":
            return game_over()
        elif result == "flee":
            show_story("You run back to the village.")
            return "Village Square"
        flags["goblin_defeated"] = True
        show_story("The goblin drops some supplies.")
        add_to_inventory("Healing Herb")
        add_to_inventory("Mana Potion")
    while True:
        show_status()
        choice = get_choice(["Use an item", "Travel to another place"])
        if choice == 1:
            item_menu()
        else:
            return travel_menu()


def wizard_tower():
    show_story("A tall stone tower rises above the hills. Wizard Orin "
               "greets you with a mysterious smile.")
    while True:
        show_status()
        choice = get_choice(["Talk to Wizard Orin", "Use an item",
                             "Travel to another place"])
        if choice == 1:
            talk_to_orin()
        elif choice == 2:
            item_menu()
        else:
            return travel_menu()


def talk_to_orin():
    # Puzzle: the player must solve a riddle to get the Cave Key
    if flags["riddle_solved"]:
        show_story("Orin: 'Good luck in the cave, hero.'")
        return
    show_story("Orin: 'Answer my riddle and the Cave Key is yours.'\n\n"
               "I speak without a mouth and hear without ears.\n"
               "I have no body, but I come alive with the wind.\n"
               "What am I?")
    attempts = 3
    solved = False
    while attempts > 0 and not solved:
        answer = input("Your answer: ").lower().strip()
        if "echo" in answer:
            solved = True
        else:
            attempts -= 1
            if attempts == 1:
                print("Wrong! You have 1 try left.")
            elif attempts > 1:
                print(f"Wrong! You have {attempts} tries left.")

    if solved:
        flags["riddle_solved"] = True
        show_story("Orin: 'Correct! It is an echo. Here is the Cave Key.'")
        add_to_inventory("Cave Key")
        show_story("Orin: 'Pick one more reward.'")
        choice = get_choice(["Moonstone Amulet (lets you speak with dragons)",
                             "Two Mana Potions"])
        if choice == 1:
            add_to_inventory("Moonstone Amulet")
        else:
            add_to_inventory("Mana Potion")
            add_to_inventory("Mana Potion")
    else:
        show_story("Orin: 'Wrong again. Come back when you have thought "
                   "about it more.'")


def dragon_cave():
    # The door must be unlocked with the Cave Key first
    if not flags["cave_unlocked"]:
        show_story("A huge stone door blocks the cave. It is locked.")
        if "Cave Key" in inventory:
            choice = get_choice(["Unlock the door with the Cave Key", "Go back"])
            if choice == 1:
                use_item("Cave Key", True)
                flags["cave_unlocked"] = True
                show_story("The door grinds open slowly.")
            else:
                return travel_menu()
        else:
            show_story("You need a key. Maybe Wizard Orin has one.")
            return travel_menu()

    show_story("Inside the cave, gold glitters everywhere. Ignis the dragon "
               "sleeps on top of the Crown of Eldoria.")
    while True:
        show_status()
        choice = get_choice(["Fight the dragon",
                             "Speak to the dragon",
                             "Sneak in and steal the Crown",
                             "Use an item",
                             "Leave the cave"])
        if choice == 1:
            return dragon_battle(0)
        elif choice == 2:
            if "Moonstone Amulet" in inventory:
                use_item("Moonstone Amulet", True)
                return ending_peace()
            show_story("The dragon cannot understand you. It wakes up "
                       "angry and burns you!")
            player["health"] = max(1, player["health"] - 10)
            return dragon_battle(0)
        elif choice == 3:
            if "Smoke Bomb" in inventory:
                use_item("Smoke Bomb", True)
                return ending_thief()
            show_story("You step on a pile of coins. CLINK! The dragon "
                       "wakes up furious!")
            return dragon_battle(3)
        elif choice == 4:
            item_menu()
        else:
            return travel_menu()


def dragon_battle(bonus_damage):
    # Fight the dragon; bonus_damage makes an angry dragon hit harder
    result = fight("Ignis the Dragon", 80, 10 + bonus_damage,
                   20 + bonus_damage, False)
    if result == "win":
        return ending_hero()
    return game_over()


# ---------------------------------------------------------
# Endings
# ---------------------------------------------------------
def ending_hero():
    show_story("=== ENDING 1: THE DRAGON SLAYER ===\n\n"
               "Ignis falls with a mighty roar. You take the Crown and "
               "carry it back to Eldoria. The villagers cheer your name "
               "and Elder Mira places the Crown on the fountain. "
               f"{player['name']} the {player['class']} is a hero forever!")
    return "end"


def ending_peace():
    show_story("=== ENDING 2: THE PEACEMAKER ===\n\n"
               "The Moonstone Amulet glows. You can understand the dragon! "
               "Ignis explains that the Crown was stolen from her nest long "
               "ago. You promise to protect her eggs, and she gives you the "
               "Crown. Dragon and village now live in peace. "
               f"{player['name']} the {player['class']} is a wise hero!")
    return "end"


def ending_thief():
    show_story("=== ENDING 3: THE GREEDY THIEF ===\n\n"
               "You throw the Smoke Bomb and grab the Crown while the "
               "dragon coughs. You sell it to Kade for a bag of gold. "
               "You are rich, but Eldoria loses its Crown and the angry "
               "dragon burns the village. "
               f"{player['name']} the {player['class']} is a villain.")
    return "end"


def game_over():
    show_story("=== GAME OVER ===\n\n"
               "Your strength fades and everything goes dark. "
               "The adventure ends here...")
    return "dead"


# ---------------------------------------------------------
# Main game loop
# ---------------------------------------------------------
def play_game():
    global current_location
    reset_game()
    create_character()
    show_story("Long ago, the Crown of Eldoria kept the kingdom safe. "
               "Now the dragon Ignis has stolen it. The villagers have "
               "no hope except you. Your adventure begins!")

    # Match each location name with its function
    places = {
        "Village Square": village_square,
        "Tavern": tavern,
        "Blacksmith": blacksmith,
        "Dark Forest": dark_forest,
        "Wizard Tower": wizard_tower,
        "Dragon Cave": dragon_cave,
    }

    # Keep moving between locations until the game ends
    while current_location != "end" and current_location != "dead":
        current_location = places[current_location]()


def main():
    print("=" * 60)
    print("      THE LOST CROWN OF ELDORIA - A TEXT ADVENTURE")
    print("=" * 60)
    while True:
        play_game()
        show_story("Would you like to play again?")
        if get_choice(["Play again", "Quit"]) == 2:
            print("Thanks for playing! Goodbye.")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGame closed. Goodbye!")
