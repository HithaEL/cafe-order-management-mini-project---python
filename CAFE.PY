print("WELCOME TO THE CAFE")

class Coffee:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Order:
    def __init__(self):
        self.items = {}  # {coffee_name: [coffee_obj, quantity]}

    def add_item(self, coffee, qty=1):
        if coffee.name in self.items:
            self.items[coffee.name][1] += qty
        else:
            self.items[coffee.name] = [coffee, qty]
        print(f"Added {qty} x {coffee.name} to your order.")

    def remove_item(self, coffee_name):
        if coffee_name in self.items:
            del self.items[coffee_name]
            print(f"{coffee_name} removed from your order.")
        else:
            print("Item not found in order.")

    def total_price(self):
        return sum(coffee.price * qty for coffee, qty in self.items.values())

    def show_order(self):
        if not self.items:
            print("No items in your order.")
            return

        print("\nYour order:")
        for i, (name, (coffee, qty)) in enumerate(self.items.items(), 1):
            print(f"{i}. {name} x{qty} - Rs.{coffee.price * qty:.2f}")

        print(f"Total: Rs.{self.total_price():.2f}\n")

    def checkout(self):
        if not self.items:
            print("Cart is empty.")
            return

        self.show_order()
        confirm = input("Proceed to checkout? (yes/no): ").strip().lower()

        if confirm == "yes":
            print("Order confirmed! Thank you!")
            self.items.clear()
        else:
            print("Checkout cancelled.")


def main():
    menu = [
        Coffee("Espresso", 250),
        Coffee("Latte", 350),
        Coffee("Cappuccino", 300),
        Coffee("Americano", 200)
    ]

    order = Order()

    while True:
        print("\n----- Coffee Menu -----")
        for i, coffee in enumerate(menu, 1):
            print(f"{i}. {coffee.name} - Rs.{coffee.price:.2f}")

        print("5. View order")
        print("6. Remove item")
        print("7. Checkout")
        print("8. Exit")

        choice = input("Select option: ")

        if choice in ['1', '2', '3', '4']:
            qty = int(input("Enter quantity: "))
            order.add_item(menu[int(choice) - 1], qty)

        elif choice == '5':
            order.show_order()

        elif choice == '6':
            name = input("Enter coffee name to remove: ")
            order.remove_item(name)

        elif choice == '7':
            order.checkout()

        elif choice == '8':
            print("Thank you for visiting the cafe! Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()