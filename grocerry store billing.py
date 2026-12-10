
print("======= GROCERY BILLING QUEUE SYSTEM =======")

customers_served = 0
total_sales = 0

serving = True
queue = []

while serving:

    name = input("\nEnter customer's name: ")

    queue.append(name)

    print(f"{name} added to the queue!")

    again = input("Add another customer? (yes/no): ").strip().lower()

    if again != "yes":
        serving = False


print("\n======= CUSTOMER QUEUE =======")

for customer in queue:
    print(customer)

print("\n======= STARTING BILLING =======")

for customer in queue:

    print(f"\nNow billing: {customer}")

    total = 0
    items_purchased = 0

    shopping = True

    while shopping:

        print("\nAvailable Grocery Items")
        print("1. Rice       - Rs. 60/kg")
        print("2. Milk       - Rs. 30/litre")
        print("3. Sugar      - Rs. 45/kg")
        print("4. Bread      - Rs. 40/packet")
        print("5. Oil        - Rs. 150/litre")

        choice = int(input("Enter item number (1-5): "))

        if choice == 1:
            item = "Rice"
            price = 60

        elif choice == 2:
            item = "Milk"
            price = 30

        elif choice == 3:
            item = "Sugar"
            price = 45

        elif choice == 4:
            item = "Bread"
            price = 40

        elif choice == 5:
            item = "Oil"
            price = 150

        else:
            print("Invalid item choice!")
            continue

        quantity = int(input(f"Enter quantity of {item}: "))

        if quantity <= 0:
            print("Please enter a valid quantity.")
            continue

        amount = price * quantity

        total += amount
        items_purchased += quantity

        print(f"{item}: {quantity} x Rs.{price} = Rs.{amount}")

        again = input("Add another item? (yes/no): ").strip().lower()

        if again != "yes":
            shopping = False

    print("\n======= CUSTOMER BILL =======")
    print("Customer name:", customer)
    print("Total items:", items_purchased)
    print("Total amount: Rs.", total)

    customers_served += 1
    total_sales += total

    print(f"Billing completed for {customer}!")

print("\n======= DAILY SALES REPORT =======")

print("Customers served:", customers_served)
print("Total sales: Rs.", total_sales)

print("\nGrocery billing session closed. Goodbye!")
