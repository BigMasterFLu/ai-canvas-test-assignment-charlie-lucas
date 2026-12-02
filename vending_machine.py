inventory = {
    "A1": {"name": "Chips", "price": 1.75},
    "A2": {"name": "Cookies", "price": 2.00},
    "B1": {"name": "Water", "price": 1.25},
    "B2": {"name": "Juice", "price": 2.50},
}


def show_menu():
    print("\n========== VENDING MACHINE ==========\n")
    for code, item in inventory.items():
        print(f"{code} - {item['name']}: ${item['price']:.2f}")
    print()


def add_to_cart(cart, code):
    if code in cart:
        cart[code] += 1
    else:
        cart[code] = 1
    print(f"Added {inventory[code]['name']}.")


def get_selections(cart):
    while True:
        choice = input("Enter a product code or type checkout: ").strip().upper()
        if choice == "CHECKOUT":
            return
        if choice in inventory:
            add_to_cart(cart, choice)
        else:
            print("Invalid product code. Try again.")


def print_receipt(cart):
    if not cart:
        print("Your cart is empty.")
        return
    print("\n========== RECEIPT ==========\n")
    total = 0.0
    for code, qty in cart.items():
        item = inventory[code]
        subtotal = item["price"] * qty
        total += subtotal
        print(f"{item['name']} x{qty}: ${subtotal:.2f}")
    print(f"\nTotal:    ${total:.2f}")


def main():
    shopping_cart = {}
    show_menu()
    get_selections(shopping_cart)
    print_receipt(shopping_cart)


main()
