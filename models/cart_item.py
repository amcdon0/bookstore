class CartItem:
    def __init__(self, book, quantity):
        self.book = book
        self.quantity = quantity

    def get_total(self):
        return self.book.price * self.quantity