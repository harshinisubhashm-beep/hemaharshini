print("Welcome to the Number Guesser!")

secret = 45
guess= 0
remaining_attempts = 5
maximum_attempts = 5
attempts = 0

while attempts < maximum_attempts:
    guess = int(input("Guess the secret number between 1 to 50: "))
    attempts += 1
    if guess == secret:
        print(f"Congratulations! You guessed the secret number {secret}.")
        break 

    else:
        print(f"Sorry, you coudnt get it")

    difference = abs(guess - secret)
    if difference <= 2:   
       print("You are Ice cold!")

    elif difference <= 5:
       print("You are cold!")

    elif difference <= 10:
       print("You are warm!")

    elif difference <= 20:        
       print("You are hot!")

remaining_attempts = maximum_attempts - attempts

print(f"You have {remaining_attempts} attempts left.\n")

if guess != secret:        
       print(f"Sorry, you coudnt get it")
       print(f"The secret number was {secret}.")



