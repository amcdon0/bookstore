from repositories.book_repository import BookRepository


class CatalogueService:

    def __init__(self):
        self.book_repo = BookRepository()

    def get_all_books(self):

        return self.book_repo.get_all_books()

    def find_book(self, book_id):

        return self.book_repo.find_by_id(book_id)

    def search_books(self, search_term):

        books = self.book_repo.get_all_books()

        return [
            book
            for book in books
            if search_term.lower()
            in book.title.lower()
        ]

    def search_by_author(self, author):

        books = self.book_repo.get_all_books()

        return [
            book
            for book in books
            if author.lower()
            in book.author.lower()
        ]