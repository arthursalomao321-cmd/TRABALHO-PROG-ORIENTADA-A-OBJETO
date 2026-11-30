from product import Product
from order import Order
from payment import Pix, CreditCard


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
        self.completed_orders = []

    def list_products(self):
        print("\n========== AVAILABLE PRODUCTS ==========")
        for number, product in enumerate(self.products, 1):
            print(f"{number} - {product.name} | $ {product.price:.2f}")
        print("----------------------------------------")
        print(f"Total registered products: {len(self.products)}")
        print("========================================")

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

        if payment is None:
            print("Invalid payment method!")
            return

        if self.order.pay(payment):
            self.completed_orders.append(self.order)
            self.order = Order()

    def start(self):
        while True:
            print(f"\nCurrent order state: {self.order.state.name}")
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
