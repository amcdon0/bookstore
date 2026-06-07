
from models.book import Book
from utils.json_storage import load_json


class BookRepository:

    def __init__(self):
        self.filename = "data/books.json"

    def get_all_books(self):

        books = load_json(self.filename)

        return [
            Book.from_dict(book)
            for book in books
        ]

    def find_by_id(self, book_id):

        books = self.get_all_books()

        for book in books:
            if book.book_id == book_id:
                return book

        return None