# This game made by Tymofij (Тимофій) And this is the first game like sims but with text and with brain, play this game if you are bored
# To contact the owner (text to me) here is some of my emails: timhereliuk@gmail.com (most popular), hereliuktymofii@gmail.com (rarely using but still use)

inventory = ["Water Bottle", "Burger"]
player_name = input("Enter player name: ")


print("Hello", player_name, "today's adventure is your house.")
print("Here you need to live your life (in code with limits). So, live your life,", player_name)

Places = [
    "Entrance",
    "Hallway",
    "Kitchen",
    "Living Room",
    "Bathroom",
    "Yard",
    "Bedroom",
    "Basement"
]

is_hungry = False
is_thirsty = False
is_tired = False
wanna_go_to_the_toilet = False
is_dog_fed = False
is_basement_unlocked = False

entrance_items = ["Keys", "Coat"]
hallway_items = ["Flashlight", "Basement Key"]
kitchen_items = ["Apple", "Water Bottle", "Snack"]
living_room_items = ["Book", "TV Remote", "Blanket"]
bathroom_items = ["Towel", "Soap"]
yard_items = ["Ball", "Dog Food", "Seed Packet"]
bedroom_items = ["Pillow", "Pajamas"]
basement_items = ["Old Chest", "Crowbar"]
moves_count = 0

current_place = "Entrance"

while True:
    moves_count += 1

    if moves_count == 10:
        is_thirsty = True
        print("System: You are feeling thirsty.")
    if moves_count == 20:
        is_hungry = True
        print("System: You are feeling hungry.")
    if moves_count == 30:
        is_tired = True
        print("System: You are feeling tired.")
    if moves_count == 40:
        wanna_go_to_the_toilet = True
        print("System: You are feeling tired.")

    if current_place == "Entrance":
        print("You are at the Entrance.")
        print("Items here:", entrance_items)
        print("Available actions: Go to the Hallway / Go to the Yard / Grab Keys / Grab Coat / Open inventory")
        Entrance_Action = input("Choose your action: ")

        if Entrance_Action == "Go to the Hallway":
            current_place = "Hallway"
        elif Entrance_Action == "Go to the Yard":
            if "Keys" in inventory:
                current_place = "Yard"
            else:
                print("The door is locked. You need Keys to go to the Yard.")
        elif Entrance_Action == "Grab Keys" and "Keys" in entrance_items:
            entrance_items.remove("Keys")
            inventory.append("Keys")
            print("You grabbed the Keys.")
        elif Entrance_Action == "Grab Coat" and "Coat" in entrance_items:
            entrance_items.remove("Coat")
            inventory.append("Coat")
            print("You grabbed the Coat.")
        elif Entrance_Action == "Open inventory":
            print("Your inventory:", inventory)
            if inventory:
                use_item = input("Type item name to use it, or press Enter to close: ")
                if use_item == "Apple" and "Apple" in inventory:
                    inventory.remove("Apple")
                    is_hungry = False
                    print("You ate the Apple. You are no longer hungry.")
                elif use_item == "Snack" and "Snack" in inventory:
                    inventory.remove("Snack")
                    is_hungry = False
                    print("You ate the Snack. You are no longer hungry.")
                elif use_item == "Water Bottle" and "Water Bottle" in inventory:
                    inventory.remove("Water Bottle")
                    is_thirsty = False
                    print("You drank water. You are no longer thirsty.")

    elif current_place == "Hallway":
        print("You are in the Hallway.")
        print("Items here:", hallway_items)
        print(
            "Available actions: Go to the Kitchen / Go to the Living Room / Go to the Bathroom / Go to the Entrance / Go to the Bedroom / Go to the Basement / Grab Flashlight / Grab Basement Key / Open inventory")
        Hallway_Action = input("Choose your action: ")

        if Hallway_Action == "Go to the Kitchen":
            current_place = "Kitchen"
        elif Hallway_Action == "Go to the Living Room":
            current_place = "Living Room"
        elif Hallway_Action == "Go to the Bathroom":
            current_place = "Bathroom"
        elif Hallway_Action == "Go to the Entrance":
            current_place = "Entrance"
        elif Hallway_Action == "Go to the Bedroom":
            current_place = "Bedroom"
        elif Hallway_Action == "Go to the Basement":
            if is_basement_unlocked:
                current_place = "Basement"
            elif "Basement Key" in inventory:
                is_basement_unlocked = True
                current_place = "Basement"
                print("You unlocked the heavy door with the Basement Key.")
            else:
                print("The basement door is locked tight. You need a Basement Key.")
        elif Hallway_Action == "Grab Flashlight" and "Flashlight" in hallway_items:
            hallway_items.remove("Flashlight")
            inventory.append("Flashlight")
            print("You grabbed the Flashlight.")
        elif Hallway_Action == "Grab Basement Key" and "Basement Key" in hallway_items:
            hallway_items.remove("Basement Key")
            inventory.append("Basement Key")
            print("You grabbed the Basement Key.")
        elif Hallway_Action == "Open inventory":
            print("Your inventory:", inventory)

    elif current_place == "Kitchen":
        print("You are in the Kitchen.")
        print("Items here:", kitchen_items)
        print("Available actions: Go to the Hallway / Grab Apple / Grab Water Bottle / Grab Snack / Open inventory")
        Kitchen_Action = input("Choose your action: ")

        if Kitchen_Action == "Go to the Hallway":
            current_place = "Hallway"
        elif Kitchen_Action == "Grab Apple" and "Apple" in kitchen_items:
            kitchen_items.remove("Apple")
            inventory.append("Apple")
            print("You grabbed an Apple.")
        elif Kitchen_Action == "Grab Water Bottle" and "Water Bottle" in kitchen_items:
            kitchen_items.remove("Water Bottle")
            inventory.append("Water Bottle")
            print("You grabbed a Water Bottle.")
        elif Kitchen_Action == "Grab Snack" and "Snack" in kitchen_items:
            kitchen_items.remove("Snack")
            inventory.append("Snack")
            print("You grabbed a Snack.")
        elif Kitchen_Action == "Open inventory":
            print("Your inventory:", inventory)

    elif current_place == "Living Room":
        print("You are in the Living Room.")
        print("Items here:", living_room_items)
        print(
            "Available actions: Go to the Hallway / Grab Book / Grab TV Remote / Grab Blanket / Watch TV / Sleep on Sofa / Open inventory")
        Living_Room_Action = input("Choose your action: ")

        if Living_Room_Action == "Go to the Hallway":
            current_place = "Hallway"
        elif Living_Room_Action == "Grab Book" and "Book" in living_room_items:
            living_room_items.remove("Book")
            inventory.append("Book")
            print("You grabbed a Book.")
        elif Living_Room_Action == "Grab TV Remote" and "TV Remote" in living_room_items:
            living_room_items.remove("TV Remote")
            inventory.append("TV Remote")
            print("You grabbed the TV Remote.")
        elif Living_Room_Action == "Grab Blanket" and "Blanket" in living_room_items:
            living_room_items.remove("Blanket")
            inventory.append("Blanket")
            print("You grabbed a Blanket.")
        elif Living_Room_Action == "Watch TV" and "TV Remote" in inventory:
            print("You use the TV Remote to watch some shows.")
        elif Living_Room_Action == "Sleep on Sofa":
            is_tired = False
            print("You took a nap. You are no longer tired.")
        elif Living_Room_Action == "Open inventory":
            print("Your inventory:", inventory)

    elif current_place == "Bathroom":
        print("You are in the Bathroom.")
        print("Items here:", bathroom_items)
        print(
            "Available actions: Go to the Hallway / Use Toilet / Grab Towel / Grab Soap / Take Shower / Open inventory")
        Bathroom_Action = input("Choose your action: ")

        if Bathroom_Action == "Go to the Hallway":
            current_place = "Hallway"
        elif Bathroom_Action == "Use Toilet":
            wanna_go_to_the_toilet = False
            print("You used the toilet.")
        elif Bathroom_Action == "Grab Towel" and "Towel" in bathroom_items:
            bathroom_items.remove("Towel")
            inventory.append("Towel")
            print("You grabbed a Towel.")
        elif Bathroom_Action == "Grab Soap" and "Soap" in bathroom_items:
            bathroom_items.remove("Soap")
            inventory.append("Soap")
            print("You grabbed Soap.")
        elif Bathroom_Action == "Take Shower" and "Soap" in inventory and "Towel" in inventory:
            print("You washed yourself with soap and dried off with the towel. You feel clean!")
        elif Bathroom_Action == "Open inventory":
            print("Your inventory:", inventory)


    elif current_place == "Yard":

        print("You are in the Yard.")

        print("Items here:", yard_items)

        if is_dog_fed:

            print("The dog is happily eating.")

        else:

            print("There is a hungry dog looking at you.")

        print(
            "Available actions: Go to the Entrance / Grab Ball / Grab Dog Food / Grab Seed Packet / Play Ball / Feed Dog / Plant Seeds / Open inventory")

        Yard_Action = input("Choose your action: ")

        if Yard_Action == "Go to the Entrance":

            current_place = "Entrance"

        elif Yard_Action == "Grab Ball" and "Ball" in yard_items:

            yard_items.remove("Ball")

            inventory.append("Ball")

            print("You grabbed the Ball.")

        elif Yard_Action == "Grab Dog Food" and "Dog Food" in yard_items:

            yard_items.remove("Dog Food")

            inventory.append("Dog Food")

            print("You grabbed Dog Food.")

        elif Yard_Action == "Grab Seed Packet" and "Seed Packet" in yard_items:

            yard_items.remove("Seed Packet")

            inventory.append("Seed Packet")

            print("You grabbed a Seed Packet.")

        elif Yard_Action == "Play Ball" and "Ball" in inventory:

            is_tired = True

            print("You play with the ball. Now you feel tired!")

        elif Yard_Action == "Feed Dog":

            if "Dog Food" in inventory:

                inventory.remove("Dog Food")

                is_dog_fed = True

                print("You fed the dog. It looks very happy!")

            else:

                print("You do not have any Dog Food.")

        elif Yard_Action == "Plant Seeds":

            if "Seed Packet" in inventory:

                inventory.remove("Seed Packet")

                print("You planted the seeds in the garden soil.")

            else:

                print("You do not have any seeds.")

        elif Yard_Action == "Open inventory":

            print("Your inventory:", inventory)

            if inventory:

                use_item = input("Type item name to use it, or press Enter to close: ")

                if use_item == "Burger" and "Burger" in inventory:

                    is_hungry = False

                    print("You ate the Burger. You are no longer hungry. (Infinite use!)")

                elif use_item == "Water Bottle" and "Water Bottle" in inventory:

                    is_thirsty = False

                    print("You drank water. You are no longer thirsty. (Infinite use!)")

    elif current_place == "Bedroom":

        print("You are in the Bedroom. It is very cozy here.")

        print("Items here:", bedroom_items)

        print("Available actions: Go to the Hallway / Grab Pillow / Grab Pajamas / Sleep in Bed / Open inventory")

        Bedroom_Action = input("Choose your action: ")

        if Bedroom_Action == "Go to the Hallway":

            current_place = "Hallway"

        elif Bedroom_Action == "Grab Pillow" and "Pillow" in bedroom_items:

            bedroom_items.remove("Pillow")

            inventory.append("Pillow")

            print("You grabbed a soft Pillow.")

        elif Bedroom_Action == "Grab Pajamas" and "Pajamas" in bedroom_items:

            bedroom_items.remove("Pajamas")

            inventory.append("Pajamas")

            print("You grabbed your Pajamas.")

        elif Bedroom_Action == "Sleep in Bed":

            is_tired = False

            print("You put on your pajamas and slept deeply in your bed. Your energy is fully restored!")

        elif Bedroom_Action == "Open inventory":

            print("Your inventory:", inventory)

            if inventory:

                use_item = input("Type item name to use it, or press Enter to close: ")

                if use_item == "Burger" and "Burger" in inventory:

                    is_hungry = False

                    print("You ate the Burger. You are no longer hungry. (Infinite use!)")

                elif use_item == "Water Bottle" and "Water Bottle" in inventory:

                    is_thirsty = False

                    print("You drank water. You are no longer thirsty. (Infinite use!)")


    elif current_place == "Basement":
        print("You are in the dark Basement.")
        print("Items here:", basement_items)
        print("Available actions: Go to the Hallway / Grab Crowbar / Force Open Chest / Open inventory")
        Basement_Action = input("Choose your action: ")

        if Basement_Action == "Go to the Hallway":
            current_place = "Hallway"
        elif Basement_Action == "Grab Crowbar" and "Crowbar" in basement_items:
            basement_items.remove("Crowbar")
            inventory.append("Crowbar")
            print("You grabbed a heavy Crowbar.")
        elif Basement_Action == "Force Open Chest" and "Old Chest" in basement_items:
            if "Crowbar" in inventory:
                basement_items.remove("Old Chest")
                print("You used the Crowbar to break open the Old Chest! Inside you find old family photos.")
            else:
                print("The Old Chest is locked and rusted. You cannot open it with your bare hands.")
        elif Basement_Action == "Open inventory":
            print("Your inventory:", inventory)
            if inventory:
                use_item = input("Type item name to use it, or press Enter to close: ")
                if use_item == "Burger" and "Burger" in inventory:
                    is_hungry = False
                    print("You ate the Burger. You are no longer hungry. (Infinite use!)")
                elif use_item == "Water Bottle" and "Water Bottle" in inventory:
                    is_thirsty = False
                    print("You drank water. You are no longer thirsty. (Infinite use!)")
    elif current_place == "Bedroom":
        print("You are in the Bedroom. It is very cozy here.")
        print("Items here:", bedroom_items)
        print("Available actions: Go to the Hallway / Grab Pillow / Grab Pajamas / Sleep in Bed / Open inventory")
        Bedroom_Action = input("Choose your action: ")

        if Bedroom_Action == "Go to the Hallway":
            current_place = "Hallway"
        elif Bedroom_Action == "Grab Pillow" and "Pillow" in bedroom_items:
            bedroom_items.remove("Pillow")
            inventory.append("Pillow")
            print("You grabbed a soft Pillow.")
        elif Bedroom_Action == "Grab Pajamas" and "Pajamas" in bedroom_items:
            bedroom_items.remove("Pajamas")
            inventory.append("Pajamas")
            print("You grabbed your Pajamas.")
        elif Bedroom_Action == "Sleep in Bed":
            is_tired = False
            print("You put on your pajamas and slept deeply in your bed. Your energy is fully restored!")
        elif Bedroom_Action == "Open inventory":
            print("Your inventory:", inventory)

    elif current_place == "Basement":
        print("You are in the dark Basement.")
        print("Items here:", basement_items)
        print("Available actions: Go to the Hallway / Grab Crowbar / Force Open Chest / Open inventory")
        Basement_Action = input("Choose your action: ")

        if Basement_Action == "Go to the Hallway":
            current_place = "Hallway"
        elif Basement_Action == "Grab Crowbar" and "Crowbar" in basement_items:
            basement_items.remove("Crowbar")
            inventory.append("Crowbar")
            print("You grabbed a heavy Crowbar.")
        elif Basement_Action == "Force Open Chest" and "Old Chest" in basement_items:
            if "Crowbar" in inventory:
                basement_items.remove("Old Chest")
                print("You used the Crowbar to break open the Old Chest! Inside you find old family photos.")
            else:
                print("The Old Chest is locked and rusted. You cannot open it with your bare hands.")
        elif Basement_Action == "Open inventory":
            print("Your inventory:", inventory)
