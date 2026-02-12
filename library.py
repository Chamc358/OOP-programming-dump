class Book:

    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

    def borrow_book(self):
        self.available = False

    def return_book(self):
        if not self.available:
            self.available = True

    def __str__(self):
        output = (f"Title: {self.title}\nAuthor: {self.author}\nisbn: {self.isbn}")
        return output

class DigitalBook(Book):

    def __init__(self, title, author, isbn):
        super().__init__(title, author, isbn)
        self.compatibility = 'Kindle'

    def add_compatibility(self, device):
        if device in ["PDF", "Kindle", "Apple"]:
            if device not in self.compatibility:
                self.compatibility += ", " + device

    def borrow_book(self):
        pass

    def return_book(self):
        pass

    def __str__(self):
        return super().__str__() + "\nCompatibility: " + self.compatibility


class Library(Book):

    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def borrow_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                book.borrow_book()
                return
                        

    def return_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                book.return_book()
                return


    def __str__(self):
        output = f"Library contents:\n"
        for book in self.books:
            output += str(book)
        return output


def test_book():
    book = Book('Frankenstein', 'Mary Shelley', '978-0486282114')
    print(book)
    # Try the methods of the Book class here and print the book object


def test_digital_book():
    digital_book = DigitalBook('Orlando: A Biography', 'Virginia Woolf', '978-0156031516')
    digital_book.add_compatibility("PDF")
    digital_book.add_compatibility("Windows")

    print(digital_book)


def test_library():
    b1 = Book("The Great Gatsby", "F. Scott Fitzgerald", "978-0743273565")
    b2 = Book("1984", "George Orwell", "978-0451524935")
    b3 = Book("Jane Eyre", "Charlotte Bronte", "978-0141441146")
    b4 = DigitalBook("1984", "George Orwell", "978-0451524935")

    library = Library()
    library.add_book(b1)
    library.add_book(b2)
    library.add_book(b3)
    library.add_book(b4)
    

    library.borrow_book(b1)
    library.borrow_book(b3)
    

    library.return_book(b1)
    library.return_book(b2)
    print(library)

test_library()
    # Add the books to the library here and try borrowing and returning them
    # Remember to print the library object at each step
