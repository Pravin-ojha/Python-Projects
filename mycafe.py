menu = {
    "coffee" : 50,
    "tea" : 20,
    "pizza" : 99,
    "burger" : 40,
    "paratha" : 25
}

# print(type(menu))

print("Welcome to my cafe : ")
print("\nToday's Menu: ")
# print("Coffee : RS50 \nTea : RS20 \nPizza : RS99 \nBurger : RS40 \nParatha : RS25\n")

for item, price in menu.items():
    print(f"{item.title()} : Rs. {price}")

order_total = 0

# item1 = input("Enter the food item you want to order : ")
# if item1 in menu:
#     order_total = order_total + menu[item1]
#     print(f"Your item {item1} has been added to the order list.")
# else:
#     print(f"The item {item1} is not present in the menu yet")

# another_order = input("Do you want to order the next item? (yes / no)")

# if(another_order == "yes"):
#     item2 = input("Enter the name of another item : ")
#     if item2 in menu:
#         order_total = order_total + menu[item2]
#         print(f"Item {item2} has been added to your order list")
#     else:
#         print(f"Item {another_order} is not available")

while True:
    item = input("\nEnter the food item you want to order : ").lower()

    if item in menu:
        order_total += menu[item]
        print(f"{item.title()} has been added to your order.")
    else:
        print(f"Sorry, {item} is not available.")

    anotherOrder = input("Do you want to order another item? (yes/no)").lower()

    if anotherOrder != "yes":
        break


print(f"Your total bill is : Rs. {order_total}")
print("Thank you fro visiting My Cafe! 😊")