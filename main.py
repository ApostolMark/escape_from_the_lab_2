print("Welcome to the laboratory! Find the key and exit through the door.")
print("Type 'help' for a list of commands.")

room = "hall"
has_key = False

while True:
    raw_input = input("\n> ")
    command = raw_input.strip().lower()

    if command == "help":
        print("Available commands:")
        print("  help - list commands")
        print("  look - describe the current room")
        print("  go <direction> - move to another room")
        print("  take <item> - pick up an item")
        print("  exit - finish the game")

    elif command == "look":
        if room == "hall":
            print("You are in the main hall. It is dark and smells of chemicals. There is a door to the north, a storage room to the east, and an exit to the south.")
        elif room == "lab":
            print("You are in the laboratory. There is a strange device on the table. The exit to the hall is to the south.")
        elif room == "storage":
            print("You are in the storage room. There are shelves with flasks around. A key is on the table. The exit to the hall is to the west.")
        elif room == "exit":
            print("You are at the exit door. You need a key to open it.")

    elif command.startswith("go "):
        direction = command[3:].strip()

        if room == "hall":
            if direction == "north":
                room = "lab"
                print("You moved to the laboratory.")
            elif direction == "east":
                room = "storage"
                print("You moved to the storage room.")
            elif direction == "south":
                room = "exit"
                print("You approached the exit door.")
            else:
                print("No such passage.")

        elif room == "lab":
            if direction == "south":
                room = "hall"
                print("You returned to the hall.")
            else:
                print("No such passage.")

        elif room == "storage":
            if direction == "west":
                room = "hall"
                print("You returned to the hall.")
            else:
                print("No such passage.")

        elif room == "exit":
            if direction == "north":
                room = "hall"
                print("You returned to the hall.")
            else:
                print("No such passage.")

    elif command.startswith("take "):
        item = command[5:].strip()

        if room == "storage" and item == "key":
            if not has_key:
                has_key = True
                print("You took the key!")
            else:
                print("You already took the key.")
        else:
            print("There is no such item here.")

    elif command == "exit":
        if has_key:
            print("Congratulations! You used the key and escaped the laboratory!")
            break
        else:
            print("The door is locked. You need a key to exit.")

    else:
        print("Unknown command. Type 'help' for a list of commands.")
        continue
