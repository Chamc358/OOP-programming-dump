class Book:

    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

    def borrow_book(self):
        self.available = False

    def return_book(self):
        if self.available:
            self.available = True

    def __str__(self):
        output = f"Title: {self.title}\n Author: {self.author}\n isbn: {self.isbn}"
        return output