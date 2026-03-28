class Book:
    def __init__(self, book_id, title, author, copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = copies

    def display_info(self):
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Copies:", self.copies)
        print()

class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book_id):
        self.borrowed_books.append(book_id)

    def return_book(self, book_id):
        if book_id in self.borrowed_books:
            self.borrowed_books.remove(book_id)

    def display_info(self):
        print("Member ID:", self.member_id)
        print("Name:", self.name)
        print("Borrowed books:", self.borrowed_books)
        print()

class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, book):
        self.books[book.book_id] = book
        print("Book added.")
        print()

    def add_member(self, member):
        self.members[member.member_id] = member
        print("Member added.")
        print()

    def issue_book(self, book_id, member_id):
        if book_id not in self.books:
            print("Book not found.")
            print()
            return
    
        if member_id not in self.members:
            print("Member not found.")
            print()
            return

        book = self.books[book_id]
        member = self.members[member_id]

        if book.copies > 0:
            member.borrow_book(book_id)
            book.copies = book.copies - 1
            print("Book issued.")
            print()
        else:
            print("No copies available.")
            print()

    def return_book(self, book_id, member_id):
        if book_id not in self.books:
            print("Book not found.")
            print()
            return

        if member_id not in self.members:
            print("Member not found.")
            print()
            return

        book = self.books[book_id]
        member = self.members[member_id]

        if book_id in member.borrowed_books:
            member.return_book(book_id)
            book.copies = book.copies + 1
            print("Book returned.")
            print()
        else:
            print("This member did not borrow the book.")
            print()

    def display_books(self):
        if len(self.books) == 0:
            print("No books in the library.")
            print()
        else:
            for book in self.books.values():
                book.display_info()

    def display_members(self):
        if len(self.members) == 0:
            print("No members in the library.")
            print()
        else:
            for member in self.members.values():
                member.display_info()

    library = Library()

while True:
    print("Library Menu")
    print("1. Add book")
    print("2. Add member")
    print("3. Issue book")
    print("4. Return book")
    print("5. Show books")
    print("6. Show members")
    print("0. Exit")

    choice = input("Choose an option: ")
    print()

    if choice == "1":
        book_id = input("Enter book ID: ")
        title = input("Enter title: ")
        author = input("Enter author: ")
        copies = int(input("Enter number of copies: "))
        print()
        book = Book(book_id, title, author, copies)
        library.add_book(book)

    if choice == "2":
        member_id = input("Enter member ID: ")
        name = input("Enter member name: ")
        print()
        member = Member(member_id, name)
        library.add_member(member)

    if choice == "3":
        book_id = input("Enter book ID: ")
        member_id = input("Enter member ID: ")
        print()
        library.issue_book(book_id, member_id)

    if choice == "4":
        book_id = input("Enter book ID: ")
        member_id = input("Enter member ID: ")
        print()
        library.return_book(book_id, member_id)

    if choice == "5":
        library.display_books()

    if choice == "6":
        library.display_members()

    if choice == "0":
        print("Program ended.")
        break
