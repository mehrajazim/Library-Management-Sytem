from models import Book, StudentMember
from system import Library

lib = Library()
lib.add_book(Book("123", "OOP in Python", "Jane Doe", "Tech Press", 2025, 2))
lib.register_member(StudentMember("S01", "Alice", "alice@email.com", "010101010"))
lib.borrow_book("S01", "123")
lib.return_book("S01", "123")
