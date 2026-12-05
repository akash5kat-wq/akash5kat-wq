"""
Program Name: inventory_system.py
Author: Akash Kathiresan
Purpose: Models a store's inventory system using Product and Inventory classes 
         to manage stock levels, sales, restocking, and total inventory valuation.
"""

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"{self.name} - ${self.price:.2f} - Qty: {self.quantity}"


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def sell_product(self, name, amount):
        for product in self.products:
            if product.name == name:
                if product.quantity >= amount:
                    product.quantity -= amount
                    print(f"Sold {amount} of {name}.")
                else:
                    print(f"Not enough {name} in stock.")
                return
        print(f"'{name}' was not found in the inventory.")

    def restock_product(self, name, amount):
        for product in self.products:
            if product.name == name:
                product.quantity += amount
                print(f"Restocked {amount} of {name}.")
                return
        print(f"'{name}' was not found in the inventory.")

    def total_value(self):
        total = 0.0
        for product in self.products:
            total += product.price * product.quantity
        return total

    def display_products(self):
        print("Inventory:")
        for product in self.products:
            print(product)


# Part 3 - Create and use the objects
if __name__ == "__main__":
    # Create three Product objects
    notebook = Product("Notebook", 3.50, 20)
    pen = Product("Pen", 1.25, 50)
    backpack = Product("Backpack", 29.99, 5)

    # Create one Inventory object and add the products
    store_inventory = Inventory()
    store_inventory.add_product(notebook)
    store_inventory.add_product(pen)
    store_inventory.add_product(backpack)

    # Display the inventory and print the total inventory value
    store_inventory.display_products()
    print(f"Total inventory value: ${store_inventory.total_value():.2f}")

    # Sell 10 pens
    store_inventory.sell_product("Pen", 10)

    # Try to sell 8 backpacks (not enough stock)
    store_inventory.sell_product("Backpack", 8)

    # Restock 10 backpacks
    store_inventory.restock_product("Backpack", 10)

    # Try to sell a "Stapler" (not in inventory)
    store_inventory.sell_product("Stapler", 1)

    # Display the inventory and print the total value again
    store_inventory.display_products()
    print(f"Total inventory value: ${store_inventory.total_value():.2f}")