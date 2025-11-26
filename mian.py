"""
Aldo Fernandez and Dylan Dougherty
April 22, 2025
Description: User picks a character, then adds items to boost stats, and face three monster trials.
"""
from bard import Bard
from warrior import Warrior
from wizard import Wizard
from cloak import Cloak
from ring import Ring
from shield import Shield
from check_input import get_int_range
import random
=

def main():

    print("Character Maker!")

    # User chooses a character
    print("Choose a starting character:")
    print("1. Bard\n2. Warrior\n3. Wizard")
    choice = get_int_range("> ", 1, 3)
    if choice == 1:
        character = Bard()
    elif choice == 2:
        character = Warrior()
    else:
        character = Wizard()
    print(character)

    # User chooses two items that boost character stats
    items = {1: Shield, 2: Ring, 3: Cloak}
    item_names = {1: "Sturdy Shield", 2: "Magic Ring", 3: "Protective Cloak"}
    available_items = list(item_names.keys())

    for i in range(2):
        print(f"Choose {2 - i} items:")
        # Displays remaining items with re indexed numbers
        for index, key in enumerate(available_items, 1):
            print(f"{index}. {item_names[key]}")
        choice = get_int_range("> ", 1, len(available_items))
        selected_item = available_items[choice - 1]
        available_items.remove(selected_item)
        character = items[selected_item](character)
        print(character)

    # Monsters
    monsters = [
        ("Spiked Dragon", 0, 6),
        ("Orc Warlord", 1, 5),
        ("Shadow Knight", 2, 4),
        ("Lava Monster", 3, 3),
        ("Fiendish Ghoul", 4, 2),
        ("Goblin Mage", 5, 1),
        ("Dark Magician", 6, 0)
    ]
    passes = 0
    failures = 0
    print("You must pass two of the following three trials!")

    for trial in range(1, 4):
        if failures >= 2:
            break
        monster = random.choice(monsters)
        print(f"\nTrial {trial} of 3:")
        print(f"You encounter a {monster[0]}")
        print(f"MR: {monster[1]}\nSTR: {monster[2]}")
        print("Fight:\n1. Battle\n2. Dodge")
        action = get_int_range("> ", 1, 2)
        # Battle
        if action == 1:
            if (character.magic_resistance() >= monster[1] and
                    character.strength() >= monster[2]):
                print(f"You battle with the {monster[0]} and easily defeat it.")
                print("You have passed this trial.")
                passes += 1
            else:
                print(f"You battle with the {monster[0]} but are defeated.")
                print("You have failed this trial.")
                failures += 1
        else:  # Dodge
            if random.random() < 0.25:
                print(f"You successfully dodge the {monster[0]}'s attack.")
                print("You have passed this trial.")
                passes += 1
            else:
                print(f"You attempt to dodge the {monster[0]}, but it manages to hit you.")
                print("You have failed this trial.")
                failures += 1

    # Determines outcome of the game
    if passes >= 2:
        print("You have passed the three trials...barely.")
    else:
        print("You have failed to pass the trials.")


if __name__ == "__main__":
    main()