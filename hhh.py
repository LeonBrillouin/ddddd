class Book :
    def __init__(self, title, author,):
            self.title = title
            self.author = author
            self.is_available = True
    def borrow(self) :
        if self.is_available :
            self.is_available = False
            print(f"The book  {self.title} was borrowed")
        else :
            print(f"The book had already {self.title} borrowed")

    def return_book(self) :
        self.is_available = True
        print(f"The book {self.title} was returned")


class User :
    def __init__(self,name,):
        self.name = name
        self.borrowed_books = []
    def return_book(self,book) :
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
        else:
            print(f"{self.name} does not have this book")
    def borrow_book(self,book):
        if book.is_available:
            book.borrow()
            self.borrowed_books.append(book)
        else:
            print(f"{book.title} is not available")
class Library :
    def __init__(self):
        self.books = []
        self.users = []
    def add_book(self,book) :
        self.books.append(book)
        print(self.books)
    def add_user(self,x) :
        self.users.append(x)
        print(self.users)
    def list_available_books(self) :
        for book in self.books:
            if book.is_available:
                print(book)

mybook= Library(self,444444)
lib= Library()
lib.add_book(mybook)
lib.add_book("fff")
lib.add_book("fff")










