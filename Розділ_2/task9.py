from abc import ABC, abstractmethod

class LibraryItem(ABC):
    def __init__(self, title):
        self.title = title
        self.__is_borrowed = False

    @abstractmethod
    def get_info(self):
        pass

    def check_out(self):
        if not self.__is_borrowed:
            self.__is_borrowed = True
            return True
        return False

class Book(LibraryItem):
    def __init__(self, title, author):
        super().__init__(title)
        self.author = author

    def get_info(self):
        return f"Book: '{self.title}' by {self.author}"

class Magazine(LibraryItem):
    def __init__(self, title, issue):
        super().__init__(title)
        self.issue = issue

    def get_info(self):
        return f"Magazine: '{self.title}' (Issue {self.issue})"

class Reader:
    def __init__(self, name):
        self.name = name

    def borrow(self, item):
        if item.check_out():
            print(f"{self.name} borrowed {item.get_info()}")
        else:
            print(f"Sorry, {item.title} is unavailable.")

book = Book("The Great Gatsby", "F. Scott Fitzgerald")
mag = Magazine("National Geographic", 2024)
student = Reader("Oleg")

student.borrow(book)
student.borrow(book)
student.borrow(mag)