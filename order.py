from order_states import OpenOrderState


class Order:
    def __init__(self):
        self.items = []
        self.state = OpenOrderState()

    def change_state(self, new_state):
        self.state = new_state
        print(f"Order state changed to: {self.state.name}")

    def add(self, product, quantity):
        self.state.add(self, product, quantity)

    def remove(self, index):
        self.state.remove(self, index)

    def edit(self, index, quantity):
        self.state.edit(self, index, quantity)

    def pay(self, payment):
        return self.state.pay(self, payment)

    def total(self):
        return sum(item.subtotal() for item in self.items)

    def show(self):
        print("\n========== ORDER SUMMARY ==========")
        print(f"Order state: {self.state.name}")

        if not self.items:
            print("No products added!")
        else:
            for number, item in enumerate(self.items, 1):
                print(f"\n{number} - {item.product.name}")
                print(f"Quantity: {item.quantity}")
                print(f"Unit price: $ {item.product.price:.2f}")
                print(f"Subtotal: $ {item.subtotal():.2f}")

        print("-----------------------------------")
        print(f"Total products: {sum(item.quantity for item in self.items)}")
        print(f"Total amount: $ {self.total():.2f}")
        print("===================================")
