print("Swimming pool checker")
print("Answer 3 quick questions and I will check if you can go swimming!\n")

age = int(input("What is your age? (in years): ").strip())
weather = int(input("What is the temperature outside? : ").strip())
swimming_pool_temperature = int(input("What is the temperature of the swimming pool? (in Celsius): ").strip())
health_condition = input("Do you have any health conditions? (yes/no): ").strip().lower()

print()
print("=== Swimming pool check results ===")
print("-" * 35)

if age < 3:
    print("Age check: You are too young to go swimming. Please wait until you are older.")
elif age >= 3 and age <= 12:
    print("Age check: You are allowed to go swimming, but make sure to have adult supervision.")
elif age > 12:
    print("Age check: You are allowed to go swimming. Enjoy your time in the pool!")

if weather < 20:
    print("Weather check: It is too cold outside to go swimming. Please wait for warmer weather.")
elif weather >= 20 and weather <= 30:
    print("Weather check: The weather is suitable for swimming. Enjoy your time in the pool!")
if swimming_pool_temperature < 25:
    print("Swimming pool temperature check: The swimming pool is too cold. Please wait for it to warm up.")
elif swimming_pool_temperature >= 25 and swimming_pool_temperature <= 30:
    print("Swimming pool temperature check: The swimming pool is at a comfortable temperature for swimming. Enjoy your time in the pool!")

if health_condition == "good":
    print("Health condition check: You are in good health and can go swimming. Enjoy your time in the pool!")
elif health_condition == "not good":
    print("Health condition check: You have health conditions that may prevent you from swimming. Please consult a doctor before going swimming.")
elif health_condition == "just okay":
    print("Health condition check: You have some health conditions that may affect your swimming. Please consult a doctor before going swimming.")




    