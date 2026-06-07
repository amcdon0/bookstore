class Book:
    def __init__(
        self,
        book_id,
        title,
        author,
        isbn,
        price,
        stock
    ):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.price = price
        self.stock = stock

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "price": self.price,
            "stock": self.stock
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["book_id"],
            data["title"],
            data["author"],
            data["isbn"],
            data["price"],
            data["stock"]
        )