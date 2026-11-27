print("===== RESTAURANT MENU =====")
print("1. Pizza       - Rs. 150")
print("2. Burger      - Rs. 100")
print("3. Sandwich    - Rs. 80")
print("4. Dosa        - Rs. 50")
print("5. Coffee      - Rs. 40")
name = input("\nEnter customer name: ")
choice = int(input("Select food item (1-5): "))
quantity = int(input("Enter quantity: "))
if choice == 1:
    item = "Pizza"
    price = 150
elif choice == 2:
    item = "Burger"
    price = 100
elif choice == 3:
    item = "Sandwich"
    price = 80
elif choice == 4:
    item = "Dosa"
    price = 50
elif choice == 5:
    item = "Coffee"
    price = 40
else:
    print("Invalid selection!")
    exit()
total = price * quantity
discount=total*5
finalbill=total-discount
print("\n===== CUSTOMER BILL =====")
print("Customer Name:", name)
print("Food Item:", item)
print("Quantity:", quantity)
print("Price:", price)
print("Total Bill: Rs.", total)
print("Final Bill: Rs.", finalbill)

