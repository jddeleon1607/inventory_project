# Dictionary to store inventory items and their quantities
inventory = {
    "Biko": 10,
    "Sapin-Sapin": 8,
    "Pichi-Pichi": 12,
    "Palitaw": 6
}

LOW_STOCK_THRESHOLD = 5


def check_low_stock(item):
    """Print a low-stock alert if item is below threshold."""
    if inventory[item] < LOW_STOCK_THRESHOLD:
        print(f"LOW STOCK ALERT: Restock {item} soon!")


def display_inventory():
    """Display all items and their stock quantities."""
    print("\n=== CURRENT INVENTORY ===")
    for item, quantity in inventory.items():
        if quantity < LOW_STOCK_THRESHOLD:
            print(f"{item}: {quantity}  *** LOW STOCK ***")
        else:
            print(f"{item}: {quantity}")
    print()


def add_stock():
    """Add stock to an existing item."""
    item = input("Enter item name to add stock: ")

    if item in inventory:
        try:
            quantity = int(input("Enter quantity to add: "))
            inventory[item] += quantity
            print(f"{quantity} units added to {item}.")
            check_low_stock(item)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    else:
        print("Item not found in inventory.")


def remove_stock():
    """Remove stock from an existing item."""
    item = input("Enter item name to remove stock: ")

    if item in inventory:
        try:
            quantity = int(input("Enter quantity to remove: "))

            if quantity > inventory[item]:
                print("Not enough stock available.")
            else:
                inventory[item] -= quantity
                print(f"{quantity} units removed from {item}.")
                check_low_stock(item)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    else:
        print("Item not found in inventory.")


def show_menu():
    """Display the main menu."""
    print("=== INVENTORY MANAGEMENT SYSTEM ===")
    print("1. Display Inventory")
    print("2. Add Stock")
    print("3. Remove Stock")
    print("4. Exit")


def main():
    """Main program loop."""
    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            display_inventory()
        elif choice == "2":
            add_stock()
        elif choice == "3":
            remove_stock()
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 4.")


if __name__ == "__main__":
    main()