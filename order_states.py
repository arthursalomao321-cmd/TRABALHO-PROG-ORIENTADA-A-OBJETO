from abc import ABC, abstractmethod
from order_item import OrderItem


# State: define as operações que cada estado do pedido deve implementar.
class OrderState(ABC):
    @property
    @abstractmethod
    def name(self):
        pass

    @abstractmethod
    def add(self, order, product, quantity):
        pass

    @abstractmethod
    def remove(self, order, index):
        pass

    @abstractmethod
    def edit(self, order, index, quantity):
        pass

    @abstractmethod
    def pay(self, order, payment):
        pass


class OpenOrderState(OrderState):
    @property
    def name(self):
        return "Open"

    def add(self, order, product, quantity):
        if quantity <= 0:
            print("Invalid quantity!")
            return

        for item in order.items:
            if item.product == product:
                item.quantity += quantity
                print("Quantity updated!")
                return

        order.items.append(OrderItem(product, quantity))
        print(f"{product.name} added to the order!")

    def remove(self, order, index):
        if 0 <= index < len(order.items):
            print(f"{order.items.pop(index).product.name} removed!")
        else:
            print("Product not found!")

    def edit(self, order, index, quantity):
        if 0 <= index < len(order.items) and quantity > 0:
            order.items[index].quantity = quantity
            print("Quantity changed successfully!")
        else:
            print("Invalid data!")

    def pay(self, order, payment):
        if not order.items:
            print("Add products before checkout!")
            return False

        if payment.pay(order.total()):
            order.change_state(PaidOrderState())
            print("Purchase completed successfully!")
            return True
        return False


class PaidOrderState(OrderState):
    @property
    def name(self):
        return "Paid"

    def add(self, order, product, quantity):
        print("This order has already been paid and cannot be changed.")

    def remove(self, order, index):
        print("This order has already been paid and cannot be changed.")

    def edit(self, order, index, quantity):
        print("This order has already been paid and cannot be changed.")

    def pay(self, order, payment):
        print("This order has already been paid.")
        return False
