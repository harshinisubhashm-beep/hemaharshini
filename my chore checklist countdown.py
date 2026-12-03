total_chores = 4
original_count = total_chores
print(f"You have {original_count} chores to finish today!\n")

completed_count = 0
chore_num = 1
while chore_num <= total_chores:
     if  chore_num == 1: next_chore = "Make your bed"
     elif chore_num == 2: next_chore = "Feed the pet"
     elif chore_num == 3: next_chore = "Takeout the trash"
     else: next_chore = "wash the dishes"

     answer = input(f"Have you finished: {next_chore}? (yes/no): ")

     if answer == "yes":
            completed_count += 1
            chore_num += 1
            print("Great job! chore completed.")
     else:    
            print("Okay, finish it and  check again!")

            print("chores remaining:", total_chores - completed_count)
            print()

print("===== ALL CHORES COMPLETED =====")
print("great work fifnishing your entire checklist today\n")

print("Now lets safely peek at an infinite loop...")
test_value = 0
saftey_counter = 0
while test_value <= 0:
        print("This condition never changes, so this loop will run forever!")
        safety_counter += 1
        if safety_counter == 3:
                print("(stopping here on purpose - a real infinite loop never stops on its own!)")
                break

print("\n===== CHORE CHECKLIST SUMMARY =====")
print("chores assigned today :", orginal_count)
print("chores completed:", completed_count)
print("chores remaining:", total_chores - completed_count)

