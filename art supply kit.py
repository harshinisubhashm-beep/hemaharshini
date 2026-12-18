def greet_customer():
    print("Wellcome to art supply store!!!!")
    print("All art supply from a-z are available here")

greet_customer()

price_per_item = float(input("Enter the price per unit"))
items_sold = int(input('Enter the no of items sold '))

def calculate_total(price, items):
    total = price * items
    return total

total_cost = calculate_total(price_per_item, items_sold)

rounded_total = round(total_cost, 2)
print("Total cost:", rounded_total)

amount_paid = float(input("Enter the amount paid by the customer"))

def calculate_change(paid, total):
    change = paid - total
    return change

change_due = calculate_change(amount_paid, rounded_total)
rounded_change = round(change_due, 2)

def thank_you_message(items):
    if items >= 5:
        return "Wow. big order! THXXX"
    else:
        return "Thanks for visiting"

print("")
print("ART SUPPLY SHOP")
print("Price per item:" , price_per_item)
print("Items_sold:", items_sold)
print("Total_Cost:", rounded_total)
print("Amount paid:", amount_paid)
print("change due:", rounded_change)
print("thankyou message:", thank_you_message(items_sold) )
print("==============================================")