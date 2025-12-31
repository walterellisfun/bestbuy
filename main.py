"""Main entry point for Best Buy store management system."""

from products import Product
from store import Store


def start(store):
    """
    Start the interactive store management menu.

    Args:
        store: Store instance to manage
    """
    while True:
        print("\n   Store Menu")
        print("   ----------")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        choice = input("Please choose a number: ")

        if choice == "1":
            list_all_products(store)
        elif choice == "2":
            show_total_amount(store)
        elif choice == "3":
            make_order(store)
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Invalid choice. Please try again.")


def list_all_products(store):
    """
    Display all active products in the store.

    Args:
        store: Store instance
    """
    print("\n------")
    active_products = store.get_all_products()
    if not active_products:
        print("No active products in store.")
    else:
        for index, product in enumerate(active_products, start=1):
            print(f"{index}. {product.show()}")
    print("------")


def show_total_amount(store):
    """
    Display the total quantity of all products in the store.

    Args:
        store: Store instance
    """
    total = store.get_total_quantity()
    print(f"\nTotal of {total} items in store")


def make_order(store):
    """
    Process a customer order interactively.

    Args:
        store: Store instance
    """
    print("\n------")
    active_products = store.get_all_products()
    if not active_products:
        print("No active products available for ordering.")
        return

    for index, product in enumerate(active_products, start=1):
        print(f"{index}. {product.show()}")
    print("------")

    print("When you want to finish order, enter empty text.")

    shopping_list = []

    while True:
        product_choice = input("Which product # do you want? ")

        if not product_choice:
            break

        try:
            product_index = int(product_choice) - 1
            if product_index < 0 or product_index >= len(active_products):
                print("Error: Invalid product number!")
                continue

            product = active_products[product_index]

            quantity_input = input("What amount do you want? ")
            if not quantity_input:
                break

            quantity = int(quantity_input)
            if quantity <= 0:
                print("Error: Quantity must be positive!")
                continue

            shopping_list.append((product, quantity))
            print("Product added to list!")

        except ValueError:
            print("Error: Invalid input!")
            continue

    if shopping_list:
        try:
            total_price = store.order(shopping_list)
            print(f"\nOrder made! Total payment: ${total_price:.2f}")
        except ValueError as e:
            print(f"\nError while making order: {e}")
    else:
        print("\nNo items ordered.")


def main():
    """Initialize the store and start the menu system."""
    product_list = [
        Product("MacBook Air M2", price=1450, quantity=100),
        Product("Bose QuietComfort Earbuds", price=250, quantity=50),
        Product("Google Pixel 7", price=500, quantity=25)
    ]

    best_buy = Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()
