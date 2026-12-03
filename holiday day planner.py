
print("====== Holiday Day Planner ======")
print("Answer 2 quick questions and I will help you plan your holiday!\n")

print("1 - Beach holiday")
print("2 - Mountain hiking")

choice = int(input("Enter your choice (1 or 2): "))
print()

if choice == 1:
    print("Choose your beach activity:")
    print("1 - Swimming")
    print("2 - Sandcastle building")

    beach_activity = int(input("Enter your choice (1 or 2): "))
    print()

    if beach_activity == 1:
        print("Enjoy your swimming!")
        print("Best time: Morning")
        print("Reminder: Carry sunscreen and a towel.")

    elif beach_activity == 2:
        print("Enjoy building sandcastles!")
        print("Best time: Afternoon")
        print("Reminder: Carry a bucket and spade.")

    else:
        print("Invalid activity choice!")

elif choice == 2:
    print("Choose your mountain activity:")
    print("1 - Hiking")
    print("2 - Camping")

    mountain_activity = int(input("Enter your choice (1 or 2): "))
    print()

    if mountain_activity == 1:
        print("Enjoy your hiking!")
        print("Best time: Morning")
        print("Reminder: Carry a water bottle and map.")

    elif mountain_activity == 2:
        print("Enjoy your camping!")
        print("Best time: Evening")
        print("Reminder: Carry a tent and sleeping bag.")

    else:
        print("Invalid activity choice!")

else:
    print("That was not a valid choice!")
    print("Enter 1 for beach holiday or 2 for mountain hiking.")

print("=====================================")
print("          Holiday Planner")
print("=====================================")
