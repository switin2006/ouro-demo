"""The products on sale."""


class Catalog:
    def __init__(self, products):
        """Products are dicts with a "name", a "price" and, if known, a "description"."""
        self.products = list(products)

    def search(self, words):
        """Products whose name or description contains the words, in any letter case."""
        words = words.lower()
        return [
            p for p in self.products
            if words in p["name"].lower() or words in p["description"].lower()
        ]
