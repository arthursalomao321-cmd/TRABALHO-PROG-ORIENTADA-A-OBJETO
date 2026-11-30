
from abc import ABC, abstractmethod


# PRODUCT CLASS
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


# ORDER ITEM CLASS
class OrderItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def subtotal(self):
        return self.product.price * self.quantity


# ORDER CLASS
class Order:
    def __init__(self):
        self.items = []

    def add(self, product, quantity):
        if quantity <= 0:
            print("Invalid quantity!")
            return

        for item in self.items:
            if item.product == product:
                item.quantity += quantity
                print("Quantity updated!")
                return

        self.items.append(OrderItem(product, quantity))
        print(f"{product.name} added to the order!")

    def remove(self, index):
        if 0 <= index < len(self.items):
            print(f"{self.items.pop(index).product.name} removed!")
        else:
            print("Product not found!")

    def edit(self, index, quantity):
        if 0 <= index < len(self.items) and quantity > 0:
            self.items[index].quantity = quantity
            print("Quantity changed successfully!")
        else:
            print("Invalid data!")

    def total(self):
        return sum(item.subtotal() for item in self.items)

    def show(self):
        print("\n========== ORDER SUMMARY ==========")

        if not self.items:
            print("No products added!")
        else:
            for n, item in enumerate(self.items, 1):
                print(f"\n{n} - {item.product.name}")
                print(f"Quantity: {item.quantity}")
                print(f"Unit price: $ {item.product.price:.2f}")
                print(f"Subtotal: $ {item.subtotal():.2f}")

        print("-----------------------------------")
        print(f"Total products: {sum(i.quantity for i in self.items)}")
        print(f"Total amount: $ {self.total():.2f}")
        print("===================================")


# STRATEGY DESIGN PATTERN
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


# PIX PAYMENT
class Pix(Payment):
    def pay(self, amount):
        print(f"\nPayment of $ {amount:.2f} completed via PIX!")
        return True


# CREDIT CARD PAYMENT
class CreditCard(Payment):
    def pay(self, amount):
        print(f"\nPayment of $ {amount:.2f} completed via CREDIT CARD!")
        return True


# MAIN STORE CLASS
class Store:
    def __init__(self):
        self.products = [
            Product("Keyboard", 150.00),
            Product("Mouse", 80.00),
            Product("Monitor", 750.00),
            Product("Headset", 120.00),
            Product("Mousepad", 40.00)
        ]

        self.order = Order()

    # SHOW AVAILABLE PRODUCTS
    def list_products(self):
        print("\n========== AVAILABLE PRODUCTS ==========")

        for n, product in enumerate(self.products, 1):
            print(f"{n} - {product.name} | $ {product.price:.2f}")

        print("----------------------------------------")
        print(f"Total registered products: {len(self.products)}")
        print("========================================")

    # ADD PRODUCT
    def add_product(self):
        self.list_products()

        try:
            index = int(input("\nChoose a product: ")) - 1
            quantity = int(input("Enter quantity: "))

            if not 0 <= index < len(self.products):
                print("Product not found!")
                return

            self.order.add(self.products[index], quantity)

        except ValueError:
            print("Please enter valid numbers!")

    # REMOVE PRODUCT
    def remove_product(self):
        if not self.order.items:
            print("Your order is empty!")
            return

        self.order.show()

        try:
            index = int(input("Product number to remove: ")) - 1
            self.order.remove(index)
        except ValueError:
            print("Invalid number!")

    # EDIT QUANTITY
    def edit_quantity(self):
        if not self.order.items:
            print("Your order is empty!")
            return

        self.order.show()

        try:
            index = int(input("Product number: ")) - 1
            quantity = int(input("New quantity: "))
            self.order.edit(index, quantity)
        except ValueError:
            print("Please enter valid numbers!")

    # COMPLETE PURCHASE
    def checkout(self):
        if not self.order.items:
            print("Add products before checkout!")
            return

        self.order.show()

        confirm = input("\nConfirm purchase? (Y/N): ").upper()

        if confirm != "Y":
            print("Purchase canceled! You can continue editing your order.")
            return

        print("\nChoose payment method:")
        print("1 - PIX")
        print("2 - CREDIT CARD")

        option = input("Choose: ")

        payment = Pix() if option == "1" else CreditCard() if option == "2" else None

        if payment:
            if payment.pay(self.order.total()):
                print("Purchase completed successfully!")
                self.order = Order()
        else:
            print("Invalid payment method!")

    # MAIN MENU
    def start(self):
        while True:
            print("""
========== STORE SYSTEM ==========
1 - View products
2 - Add product
3 - View order
4 - Remove product
5 - Edit quantity
6 - Complete purchase
0 - Exit
==================================
""")

            option = input("Choose an option: ")

            if option == "1":
                self.list_products()

            elif option == "2":
                self.add_product()

            elif option == "3":
                self.order.show()

            elif option == "4":
                self.remove_product()

            elif option == "5":
                self.edit_quantity()

            elif option == "6":
                self.checkout()

            elif option == "0":
                print("Thank you for using our store system!")
                break

            else:
                print("Invalid option! Try again.")


# PROGRAM EXECUTION
if __name__ == "__main__":
    store = Store()
    store.start()
