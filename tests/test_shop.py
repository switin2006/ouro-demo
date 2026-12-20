from datetime import date

import pytest

from tinyshop.cart import Cart
from tinyshop.catalog import Catalog
from tinyshop.invoice import due_date, invoice
from tinyshop.money import show, to_cents


def test_cart_total():
    cart = Cart()
    cart.add("Pen", "1.50", 3)
    cart.add("Notebook", "4.00")
    assert cart.total() == 850


def test_cart_rejects_zero():
    with pytest.raises(ValueError):
        Cart().add("Pen", "1.50", 0)


def test_money():
    assert to_cents("12.50") == 1250
    assert to_cents("12") == 1200
    assert show(1205) == "12.05"


def test_due_date():
    assert due_date(date(2026, 3, 10)) == date(2026, 4, 10)


def test_due_date_december():
    assert due_date(date(2026, 12, 15)) == date(2027, 1, 15)


def test_due_date_january_last_day():
    assert due_date(date(2026, 1, 31)) == date(2026, 2, 28)


def test_invoice():
    cart = Cart()
    cart.add("Pen", "1.50", 2)
    text = invoice("Sam", cart, date(2026, 3, 10))
    assert "Total 3.00" in text and "Please pay by 2026-04-10" in text


def test_search():
    catalog = Catalog([
        {"name": "Pen", "price": "1.50", "description": "Writes blue"},
        {"name": "Mug", "price": "8.00", "description": "Holds coffee"},
    ])
    assert [p["name"] for p in catalog.search("BLUE")] == ["Pen"]
