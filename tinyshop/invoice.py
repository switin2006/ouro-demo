"""Invoices."""
import calendar

from tinyshop.money import show


def due_date(sent):
    """An invoice is due one month after it was sent."""
    year = sent.year + (sent.month == 12)
    month = 1 if sent.month == 12 else sent.month + 1
    day = min(sent.day, calendar.monthrange(year, month)[1])
    return sent.replace(year=year, month=month, day=day)


def invoice(customer, cart, sent):
    """The invoice as text."""
    lines = [f"Invoice for {customer}", ""]
    for name, (price, quantity) in cart.items.items():
        lines.append(f"{quantity} x {name:<20} {show(price * quantity):>10}")
    lines += ["", f"Total {show(cart.total())}", f"Please pay by {due_date(sent)}"]
    return "\n".join(lines)
