from models import Book, StudentMember, Transaction

member = StudentMember("S01", "Alice", "alice@email.com", "010101010")
book = Book("123", "OOP in Python", "Jane Doe", "Tech Press", 2025, 3)
tx = Transaction(member, book)
print(tx)
print("Is overdue:", tx.is_overdue())
print(tx.book)
print(member.borrowed_books)