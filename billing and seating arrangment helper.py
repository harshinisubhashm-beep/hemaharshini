

# Bill & Seating Helper
 
# PART 1: Define a function using positional arguments

# PART 1: Define a function to calculate the total bill

def total_bill(bill_amount, tip_per):
    tip_amount = bill_amount * tip_per / 100
    return round(bill_amount + tip_amount, 2)


# Calculate final bill after adding tip

while True:
    bill = input("Enter bill amount (or type 'done' to stop): ")

    if bill == 'done':
        break

    tip = float(input("Enter tip percentage: "))

    result = total_bill(float(bill), tip)

    print(f"Please pay ${result}")


# PART 2: Call the function with positional arguments

print("Total bill:", total_bill(150, 20))


# PART 3: Define a recursive function with a docstring

def seating_arrangements(guests):
    '''This is a recursive function to find the number of seating arrangements for guests.'''

    # Base case
    if guests == 0 or guests == 1:
        return 1

    # Recursive case
    else:
        return guests * seating_arrangements(guests - 1)


# PART 4: Access and print the docstring

print(seating_arrangements.__doc__)


# PART 5: Display seating arrangement results

print("Seating arrangements for 1 guest:", seating_arrangements(1))
print("Seating arrangements for 2 guests:", seating_arrangements(2))
print("Seating arrangements for 3 guests:", seating_arrangements(3))
print("Seating arrangements for 5 guests:", seating_arrangements(5))
