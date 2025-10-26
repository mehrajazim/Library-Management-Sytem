from abc import ABC, abstractmethod
from enum import Enum
from typing import List
from transaction import Transaction

class MemberType(Enum):
    STUDENT: str = "student"
    FACULTY: str = "faculty"
    REGULAR: str = "regular"
    
class Member(ABC):
    def __init__(self, member_id: str, name: str, email: str, phone: str)->None:
        self._member_id: str = member_id
        self._name: str = name
        self._email: str = email
        self._phone: str = phone
        self._borrowed_books: List[Transaction] = []  # List of borrowed book ISBNs
        self._fines: float = 0.0  # Total fines owed
        
    @property
    def member_id(self) -> str:
        return self._member_id
    
    @property
    def name(self) -> str:
        return self._name   
    @property
    def email(self) -> str:
        return self._email
    
    @property
    def phone(self) -> str:
        return self._phone
    @property
    def borrowed_books(self) -> List[Transaction]:
        return self._borrowed_books
    
    @property
    def fines(self) -> float:
        return self._fines
    
    def add_fine(self, amount: float) -> None:
        self._fines += amount
    
    def pay_fine(self, amount: float) -> None:
        self._fines = max(0, self._fines - amount)


    @abstractmethod
    def get_max_books(self) -> int:
        pass
    
    @abstractmethod
    def get_borrow_days(self) -> int:
        pass
    
    @abstractmethod
    def get_member_type(self) -> MemberType:
        pass
    
    def can_borrow(self) -> bool:
        return len(self._borrowed_books) < self.get_max_books()
    
    
    def __str__(self) -> str:
        return (
            f"ID: {self._member_id} | Name: {self._name} |"
            f"Type: {self.get_member_type().value} |"
            f"Books Borrowed: {len(self._borrowed_books)}/{self.get_max_books()} | "
            f"Fines: ${self._fines:.2f}"
        )
        

class StudentMember(Member):
    def get_max_books(self) -> int:
        return 3
    
    def get_borrow_days(self) -> int:
        return 14
    
    def get_member_type(self) -> MemberType:
        return MemberType.STUDENT
    
class FacultyMember(Member):
    def get_max_books(self) -> int:
        return 10
    
    def get_borrow_days(self) -> int:
        return 60
    
    def get_member_type(self) -> MemberType:
        return MemberType.FACULTY
    
class RegularMember(Member):
    def get_max_books(self) -> int:
        return 5
    
    def get_borrow_days(self) -> int:
        return 30
    
    def get_member_type(self) -> MemberType:
        return MemberType.REGULAR