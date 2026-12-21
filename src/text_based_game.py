
"""Project Two: Dino Island: Rise of the Dragon."""

# Student Name: Tineshia Howard


def show_instructions():
    """Display the game objective and available commands."""
    print("Welcome to Dino Island: Rise of the Dragon!")
    print("Your goal is to collect all six items and save the island.")
    print("You must collect every item before entering Shadowclaw's Lair.")
    print()
    print("Movement commands: go north, go south, go east, go west")
    print("To collect an item: get item name")
    print("To quit the game: exit")
    print()


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    print("\n----------------------------")
    print("Current Location:", current_room)
    print("Inventory:", inventory)

    # Display the item in the current room if one is available.
    if "item" in rooms[current_room]:
        print("You see:", rooms[current_room]["item"])

    print("----------------------------")


def main():
    """Run the main gameplay loop."""

    # Create the room and item dictionary.
    rooms = {
        "Island Landing Beach": {
            "west": "Dinosaur Training Grounds",
            "north": "Shadowclaw's Lair"
        },

        "Dinosaur Training Grounds": {
            "east": "Island Landing Beach",
            "north": "Jungle Valley",
            "item": "Dinosaur Saddle"
        },

        "Jungle Valley": {
            "south": "Dinosaur Training Grounds",
            "north": "Healing Springs",
            "item": "Training Whistle"
        },

        "Healing Springs": {
            "south": "Jungle Valley",
            "east": "Volcano Cave",
            "item": "Healing Herbs"
        },

        "Volcano Cave": {
            "west": "Healing Springs",
            "east": "Dinosaur Nest",
            "item": "Fire Crystal"
        },

        "Dinosaur Nest": {
            "west": "Volcano Cave",
            "south": "Mountain Cliffs",
            "item": "Golden Dinosaur Egg"
        },

        "Mountain Cliffs": {
            "north": "Dinosaur Nest",
            "west": "Shadowclaw's Lair",
            "item": "Protective Helmet"
        },

        "Shadowclaw's Lair": {
            "south": "Island Landing Beach",
            "east": "Mountain Cliffs"
        }
    }

    # Set the player's starting room.
    current_room = "Island Landing Beach"

    # Create the player's inventory.
    inventory = []

    # Display the game instructions.
    show_instructions()

    # Create the gameplay loop.
    while True:

        # Show the player's current status.
        show_status(current_room, inventory, rooms)

        # Get the player's next command.
        command = input(
            "Enter your command: "
        ).strip().lower()

        # Exit the game if requested.
        if command == "exit":
            print("Thanks for playing Dino Island!")
            break

        # Handle movement commands.
        elif command.startswith("go "):

            direction = command[3:].strip()

            if direction in rooms[current_room]:

                # Update the player's current room.
                current_room = rooms[current_room][direction]

                print("You moved to", current_room)

                # Check if the player entered the villain's room.
                if current_room == "Shadowclaw's Lair":

                    if len(inventory) == 6:
                        print("\nYou collected all six items!")
                        print("You approach Gigantasaurus with kindness.")
                        print("He begins to trust you.")
                        print("Congratulations! You saved Dino Island!")
                    else:
                        print("\nGigantasaurus is frightened and aggressive!")
                        print("You did not collect all six items.")
                        print("You have been defeated. Game over!")

                    break

            else:
                print("You cannot go that way. Try another direction.")

        # Handle get-item commands.
        elif command.startswith("get "):

            requested_item = command[4:].strip()

            # Check whether the current room contains an item.
            if "item" in rooms[current_room]:

                room_item = rooms[current_room]["item"]

                if requested_item == room_item.lower():

                    inventory.append(room_item)

                    # Remove the item after it is collected.
                    del rooms[current_room]["item"]

                    print("You collected the", room_item + "!")

                else:
                    print("That item is not in this room.")

            else:
                print("There is no item available in this room.")

        # Handle invalid commands.
        else:
            print("Invalid command. Please try again.")


if __name__ == "__main__":
    main()

