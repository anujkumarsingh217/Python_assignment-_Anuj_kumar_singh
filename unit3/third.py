# Name: Anuj Kumar Singh
# ERP:RU-25-10250
# Unit: 3
# Question Number: 3.3
# OOP Library Management Capstone

from datetime import date


class Book:
    def __init__(self, isbn, title, author):
        if not self.validate_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
        self.fine_balance = 0.0


class Library:
    default_loan_days = 14
    borrowing_limit = 3

    def __init__(self):
        self.catalog = {}
        self.members = {}
        self.transactions = []

    @classmethod
    def set_default_loan_days(cls, days):
        if days > 0:
            cls.default_loan_days = days

    def add_book(self, book):
        if book.isbn in self.catalog:
            print("This ISBN already exists.")
            return
        self.catalog[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def search(self, keyword):
        matches = [b for b in self.catalog.values()
                   if keyword.lower() in b.title.lower() or keyword.lower() in b.author.lower()]
        for book in matches:
            print(f"{book.title} by {book.author} | ISBN: {book.isbn} | {'Available' if book.available else 'Issued'}")
        if not matches:
            print("No matching book found.")

    def issue(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.catalog.get(isbn)
        if member is None or book is None:
            print("Member or book not found.")
        elif not book.available:
            print("Book is not available.")
        elif len(member.borrowed_books) >= self.borrowing_limit:
            print("Borrowing limit reached.")
        else:
            book.available = False
            member.borrowed_books.append((isbn, date.today()))
            self.transactions.append(f"{date.today()}: {member.name} borrowed {book.title}")
            print("Book issued successfully.")

    def return_book(self, member_id, isbn, days_late=0):
        member = self.members.get(member_id)
        book = self.catalog.get(isbn)
        if member is None or book is None:
            print("Member or book not found.")
            return
        record = next((item for item in member.borrowed_books if item[0] == isbn), None)
        if record is None:
            print("This member has not borrowed that book.")
            return
        fine = max(0, days_late) * 5
        member.fine_balance += fine
        member.borrowed_books.remove(record)
        book.available = True
        self.transactions.append(f"{date.today()}: {member.name} returned {book.title}; fine Rs.{fine}")
        print(f"Book returned. Fine: Rs. {fine:.2f}")


library = Library()

while True:
    print("\n--- LIBRARY MENU ---")
    print("1.Add book  2.Register member  3.Search book")
    print("4.Issue book  5.Return book  6.Show transactions  0.Exit")
    choice = input("Enter choice: ")

    try:
        if choice == "1":
            isbn = input("ISBN (10 or 13 digits): ")
            title = input("Title: ")
            author = input("Author: ")
            library.add_book(Book(isbn, title, author))
            print("Book added.")
        elif choice == "2":
            member_id = input("Member ID: ")
            name = input("Member name: ")
            library.add_member(Member(member_id, name))
            print("Member registered.")
        elif choice == "3":
            library.search(input("Enter title or author keyword: "))
        elif choice == "4":
            library.issue(input("Member ID: "), input("ISBN: "))
        elif choice == "5":
            member_id = input("Member ID: ")
            isbn = input("ISBN: ")
            days_late = int(input("Number of days late (0 if on time): "))
            library.return_book(member_id, isbn, days_late)
        elif choice == "6":
            print("\n".join(library.transactions) if library.transactions else "No transactions yet.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Input error:", error)
