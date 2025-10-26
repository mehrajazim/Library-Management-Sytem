from typing import Dict, List, Optional
from models.book import Book
from models.member import Member
from models.transaction import Transaction

class Library:
    def __init__(self,name:str = "Azim's Library") ->None:
        self.name:str = name
        self.books: Dict[str,Book] = {}
        self.members: Dict[str,Member] = {}
        self.transactions: List[Transaction] = []
    
    def add_book(self,book:Book) -> bool:
        if book.isbn in self.books:
            print(f"Book with ISBN {book.isbn} already exists.")
            return False
        self.books[book.isbn] = book
        print(f"Book '{book.title}' added successfully.")
        return True
    
    def remove_book(self,isbn:str) -> bool:
        if isbn not in self.books:
            print(f"No book found with ISBN {isbn}.")
            return False
        book = self.books[isbn]
        if book.available_copies < book._Book__total_copies:
            print(f"Cannot remove book '{book.title}' as it is currently borrowed.")
            return False
        del self.books[isbn]
        print(f"Book '{book.title}' removed successfully.")
        return True
    
    def search_book_by_title(self,title:str) ->List[Book]:
        return [book for book in self.books.values() if title.lower() in book.title.lower()]

    def search_book_by_author(self,author:str) ->list[Book]:
        return [book for book in self.books.values() if author.lower() in book.author.lower()]
    
    def search_book_by_isbn(self,isbn: str) ->Optional[Book]:
        return self.books.get(isbn)
    
    
    #member management
    def register_member(self,member:Member) -> bool:
        if member.member_id in self.members:
            print(f"Member with ID {member.member_id} already exists.")
            return False
        self.members[member.member_id] = member
        print(f"Member '{member.name}' registered successfully.")
        return True 
    
    def find_member(self,member_id:str) ->Optional[Member]:
        return self.members.get(member_id)
    
    #book manangement
    def borrow_book(self,member_id:str, isbn: str) -> bool:
        member = self.find_member(member_id)
        if not member:
            print(f"No member found with ID {member_id}.")
            return False
        book = self.search_book_by_isbn(isbn)
        if not book:
            print(f"No book found with ISBN {isbn}.")
            return False
        if not member.can_borrow():
            print(f"Member '{member.name}' has reached the borrowing limit.")
            return False
        if member.fines > 0:
            print(f"Member '{member.name}' has outstanding fines of ${member.fines:.2f}.")
            return False
        if not book.is_available():
            print(f"No available copies for book '{book.title}'.")
            return False
        transaction = Transaction(member, book)
        self.transactions.append(transaction)
        member.borrowed_books.append(transaction)
        book.borrow()
        print(f"Book '{book.title}' borrowed successfully by member '{member.name}'.")
        return True
    def find_book_by_isbn(self, isbn: str) -> Optional[Book]:
        return self.books.get(isbn)
    def return_book(self, member_id: str, isbn: str) -> bool:
        member = self.find_member(member_id)
        book = self.find_book_by_isbn(isbn)
        if not member or not book:
            print("Invalid member or book!")
            return False
        tx = next((t for t in member.borrowed_books if t.book.isbn == isbn and t.return_date is None), None)
        if not tx:
            print(f"No active borrowing record found for '{book.title}'.")
            return False
        fine = tx.return_transaction()
        book.return_book()
        member.borrowed_books.remove(tx)
        if fine > 0:
            member.add_fine(fine)
            print(f"✓ '{book.title}' returned by {member.name} (Late! Fine: ${fine:.2f})")
        else:
            print(f"✓ '{book.title}' returned by {member.name} on time.")
        return True