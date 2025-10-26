from enum import Enum
from typing import Any
class BookStatus(Enum): #enum to represent the status of a book
    AVAILABLE: str = "available"
    BORROWED: str = "borrowed"
    RESERVED: str = "reserved"
    MAINTENANCE: str = "maintenance"
    
class Book: #book class to represent a book in the library
    def __init__(self,isbn: str,title:str, author:str, publisher:str, year:int, copies: int =1) -> None:
        self.__isbn: str = isbn
        self.__title:str = title
        self.__author: str = author
        self.__publisher: str = publisher
        self.__year: int = year
        self.__total_copies: int = copies
        self.__available_copies: int = copies
        self.__status: BookStatus = BookStatus.AVAILABLE
    
    #properties    
    @property #getter for isbn
    def isbn(self) -> str:
        return self.__isbn
    @property
    def title(self) -> str: #getter for title
        return self.__title
    @property
    def author(self) -> str: #getter for author
        return self.__author
    @property
    def publisher(self) -> str: #getter for publisher
        return self.__publisher
    @property
    def year(self) -> int: #getter for year
        return self.__year
    @property
    def available_copies(self)->int: #getter for total copies
        return self.__available_copies
    
    @property
    def status(self)->BookStatus: #getter for book status   
        return self.__status
    
    def is_available(self) -> bool: #check if book is available
        return self.__available_copies > 0
    
    def borrow(self) -> bool: #borrow a book
        if self.is_available(): #check if book is available
            self.__available_copies -= 1 #decrease available copies
            if self.__available_copies == 0: #if no copies left, change status to borrowed
                self.__status = BookStatus.BORROWED #change status
            return True #book borrowed successfully
        return False #book not available
    
    def return_book(self) -> None: #return a book
        if self.__available_copies < self.__total_copies: #check if there are borrowed copies
            self.__available_copies += 1 #increase available copies
            if self.__available_copies > 0:
                self.__status = BookStatus.AVAILABLE
                
    def __str__(self) ->str: #string representation of the book
        return f"{self.__title} ({self.__isbn}) by {self.__author}"

