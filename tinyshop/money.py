"""Amounts of money are whole cents, so nothing is lost to rounding."""


def to_cents(text):
    """Turn a price such as "12.50" or "12" into cents."""
    whole, _, cents = text.strip().partition(".")
    return int(whole) * 100 + int(cents or 0)


def show(cents):
    """Turn cents into text: 1250 becomes "12.50"."""
    return f"{cents // 100}.{cents % 100:02}"
