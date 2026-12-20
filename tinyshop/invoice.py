"""Invoices."""
from tinyshop.money import show


def due_date(sent):
    """An invoice is due one month after it was sent."""
    return sent.replace(month=sent.month + 1)


def invoice(customer, cart, sent):
    """The invoice as text."""
    lines = [f"Invoice for {customer}", ""]
    for name, (price, quantity) in cart.items.items():
        lines.append(f"{quantity} x {name:<20} {show(price * quantity):>10}")
    lines += ["", f"Total {show(cart.total())}", f"Please pay by {due_date(sent)}"]
    return "\n".join(lines)
