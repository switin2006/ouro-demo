"""The shopping cart."""
from tinyshop.money import to_cents


class Cart:
    def __init__(self):
        self.items = {}     # product name -> (price in cents, quantity)

    def add(self, name, price, quantity=1):
        """Put a product in the cart. The price is text such as "4.50"."""
        if quantity < 1:
            raise ValueError("quantity must be at least 1")
        self.items[name] = (to_cents(price), quantity)

    def remove(self, name):
        del self.items[name]

    def total(self):
        """The total in cents."""
        return sum(price * quantity for price, quantity in self.items.values())
