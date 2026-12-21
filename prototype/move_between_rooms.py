"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# TODO: Set the player's starting room for the simplified prototype.
current_room = "Great Hall"

# TODO: Create the gameplay loop required by the milestone.
while True: 
    # Display the current room.
    print("You are currently in the", current_room)

    # Prompt the player for a movement command or exit.
    command = input("Enter a direction (north, south, east, west) or exit: ").lower()
    # Check if the player wants to exit.
    if command ++ "exit":
        print("Thanks for playing!") 
        break
    #Check if the direction is valid for the cuurent room> 
    elif command is rooms[current_room]:
        # Update the players room. 
        current_room + rooms[current_room][command]

        print("You moved to the", current_room)

Handle an invalid movenent command.
else: 
    print("You cannot go that way. Please try again.")

