class VendingMachine:
    def __init__(self, soda_count, water_count, coffee_count):
        """Constructor that initializes drink counts."""
        self.soda = soda_count
        self.water = water_count
        self.coffee = coffee_count

    def purchase(self, choice):
        """Purchases a bottle of the specified drink."""
        if choice == 1 or choice == "soda":
            if self.soda > 0:
                self.soda -= 1
            else:
                print("Sorry, Soda is out of stock!")
        elif choice == 2 or choice == "coffee":
            if self.coffee > 0:
                self.coffee -= 1
            else:
                print("Sorry, Coffee is out of stock!")
        elif choice == 3 or choice == "water":
            if self.water > 0:
                self.water -= 1
            else:
                print("Sorry, Water is out of stock!")
        else:
            print("Invalid drink selection.")

    def restock(self, choice, amount):
        """Restocks the specified drink with the given amount."""
        if choice == 1 or choice == "soda":
            self.soda += amount
        elif choice == 2 or choice == "coffee":
            self.coffee += amount
        elif choice == 3 or choice == "water":
            self.water += amount
        else:
            print("Invalid drink selection.")

    def inventory(self):
        """Reports the current inventory of each drink type."""
        print("Inventory")
        print(f"Soda: {self.soda} bottles")
        print(f"Coffee: {self.coffee} bottles")
        print(f"Water: {self.water} bottles")


def main():
    # Initialize the vending machine with starting amounts (e.g., 10 of each)
    machine = VendingMachine(10, 10, 10)

    while True:
        command = input(":> ").strip().lower()

        # Check for stop words
        if command == "quit" or command == "q":
            break

        elif command == "buy":
            print("Please select an option:")
            print("1 - Soda")
            print("2 - Coffee")
            print("3 - Water")
            choice = int(input(":> "))
            machine.purchase(choice)

        elif command == "restock":
            print("Please select an option:")
            print("1 - Soda")
            print("2 - Coffee")
            print("3 - Water")
            choice = int(input(":> "))
            amount = int(input("Please enter an amount:\n:> "))
            machine.restock(choice, amount)

        elif command == "inventory":
            machine.inventory()

        else:
            print("Unknown command. Please try again.")


if __name__ == "__main__":
    main()