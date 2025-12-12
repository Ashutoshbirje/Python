inventory = []
while True:
    print("\nInventory Menu:")
    print("1. Add item")
    print("2. Remove item")
    print("3. Update item quantity")
    print("4. Display inventory")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            name = input("Enter the product name: ")
            qty = int(input("Enter the quantity: "))
            item = {"name": name, "qty": qty}
            inventory.append(item)
            print(f"{name} added to inventory.")
        case 2:
            name = input("Enter the product name to remove: ")
            for item in inventory:
                if item["name"] == name:
                    inventory.remove(item)
                    print(f"{name} removed from inventory.")
                    break
            else:
                print(f"{name} not found in inventory.")
        
        case 3:
            name = input("Enter the product name to update quantity: ")
            new_qty = int(input("Enter the new quantity: "))
            for item in inventory:
                if item["name"] == name:
                    item["qty"] = new_qty
                    print(f"Quantity of {name} updated to {new_qty}.")
                    break
            else:
                print(f"{name} not found in inventory.")
        
        case 4:
            if not inventory:
                print("Inventory is empty.")
            else:
                print("Current Inventory:")
                for item in inventory:
                    print(f"Name: {item['name']}, Quantity: {item['qty']}")
        
        case 5:
            print("Exit")
            break
        
        case _:
            print("NOT FOUND")
