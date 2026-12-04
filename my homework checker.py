print("======================================")
print("  WELCOME TO YOUR HOMEWORK CHECKER ")
print("======================================\n")

total_homework = 3
original_count= total_homework
print(f"you have {original_count} homework assignments to finish today!\n")

completed_count = 0
assignment_num = 1
while assignment_num <= total_homework:
        if assignment_num == 1: next_assignment = "Math homework"
        elif assignment_num == 2: next_assignment = "science homework"
        else: next_assignment = "history homework"
        answer = input(f"Have you finished: {next_assignment}? (yes/no): ").strip().lower()
        if answer == "yes":
                completed_count += 1
                assignment_num += 1
                print("Great job! assignment completed.")   
                print(f"You have completed {completed_count} out of {original_count} assignments.")
        else answer == "no":
                print("Okay, finish it and check again!")
                print(f"Assignment remaining: {total_homework - completed_count}\n")
                print()
             

print("===== ALL HOMEWORK COMPLETED =====")
print("great work finishing your entire homework checklist today\n")

print("Now lets safely peek at an infinite loop...")
test_value = 0
safety_counter = 0
while test_value <= 0:
        print("This condition never changes, so this loop will run forever!")
        safety_counter += 1
        if safety_counter == 3:
                print("(stopping here on purpose - a real infinite loop never stops on its own!)")
                break

print("chore checklist completed")
print("\n===== HOMEWORK CHECKLIST SUMMARY =====")
print(f"homework assigned today: {original_count}")
print(f"homework completed: {completed_count}")
print(f"homework remaining: {total_homework - completed_count}")



