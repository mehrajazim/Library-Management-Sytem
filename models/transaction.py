from datetime import datetime
from .member import Member
from typing import Optional
from .book import Book
from datetime import timedelta

class Transaction:
    def __init__(self,member:Member,book:Book,borrow_date: Optional[datetime] = None)-> None:
        self.transaction_id: str = f"T{int(datetime.now().timestamp())}"
        self.member: Member = member
        self.book: Book = book
        self.borrow_date: datetime = borrow_date if borrow_date else datetime.now()
        self.due_date: datetime = self.borrow_date + self._get_due_days()
        self.return_date: Optional[datetime] = None
        self.fine: float = 0.0
        
    def _get_due_days(self) -> timedelta:
        return timedelta(days=self.member.get_borrow_days())

    def is_overdue(self) -> bool:
        if self.return_date is not None:
            return False
        return datetime.now() > self.due_date
    
    def calculate_fine(self, fine_per_day: float = 1.0) -> float:
        if not self.is_overdue():
            return 0.0
        days_overdue: int = (datetime.now() - self.due_date).days
        self.fine = days_overdue * fine_per_day
        return self.fine

    def return_transaction(self) -> float:
        self.return_date = datetime.now()
        if self.return_date > self.due_date:
            days_overdue: int = (self.return_date - self.due_date).days
            self.fine = days_overdue * 1.0
        return self.fine


    def __str__(self) -> str:
        status: str = "Returned" if self.return_date else "Active"
        return (
            f"Transaction ID: {self.transaction_id} | "
            f"Book: {self.book.title} | "
            f"Member: {self.member.name} | "
            f"Due: {self.due_date.strftime('%Y-%m-%d')} | "
            f"Status: {status}"
        )

