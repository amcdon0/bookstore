from models.cart_item import CartItem


class ShoppingCart:

    def __init__(self):
        self.items = []

    def add_book(self, book, quantity):

        for item in self.items:
            if item.book.book_id == book.book_id:
                item.quantity += quantity
                return

        self.items.append(
            CartItem(book, quantity)
        )

    def remove_book(self, book_id):

        self.items = [
            item
            for item in self.items
            if item.book.book_id != book_id
        ]

    def get_total(self):

        return sum(
            item.get_total()
            for item in self.items
        )

    def clear(self):
        self.items.clear()