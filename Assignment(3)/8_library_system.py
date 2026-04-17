'''
Description: A basic Library Management System with borrow, return, search features and file handling.
'''

#book class created
class Book:
    def __init__(self, book_id, title, author, status="available"):
        self.id = book_id
        self.title = title
        self.author = author
        self.status = status


#library class created
class Library:
    def __init__(self, file_name="books.txt"):
        self.file_name = file_name

    #load books
    def load(self):
        books = []
        try:
            with open(self.file_name, "r") as f:
                for l in f:
                    data = l.strip().split(",")
                    if len(data) == 4:
                        books.append(Book(*data))  #takes a list and spreads its value into different arguments
        except FileNotFoundError:
            pass
        return books

    #save books
    def save(self, books):
        with open(self.file_name, "w") as f:
            for b in books:
                f.write(f"{b.id},{b.title},{b.author},{b.status}\n")

    #add books
    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")

        books = self.load()

        for b in books:
            if b.id == book_id:
                print("Book ID already exists!")
                return

        books.append(Book(book_id, title, author))
        self.save(books)

        print("Book added successfully!")

    #search books
    def search(self):
        title = input("Enter title to search: ")
        books = self.load()
        found = False

        for b in books:
            if title.lower() in b.title.lower():
                print(b.id, b.title, b.author, b.status)
                found = True

        if not found:
            print("Book not found!")

    #borrow books
    def borrow(self):
        book_id = input("Enter Book ID: ")
        books = self.load()

        for b in books:
            if b.id == book_id:
                if b.status == "available":
                    b.status = "borrowed"
                    self.save(books)
                    print("Borrowed successfully!")
                else:
                    print("Already borrowed!")
                return

        print("Book not found!")

    #return books
    def return_book(self):
        book_id = input("Enter Book ID: ")
        books = self.load()

        for b in books:
            if b.id == book_id:
                if b.status == "borrowed":
                    b.status = "available"
                    self.save(books)
                    print("Returned successfully!")
                else:
                    print("Book was not borrowed!")
                return

        print("Book not found!")


#main
def library_system():
    lib = Library()

    while True:
        print("\nLibrary System")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Enter a valid number!")
            continue

        if choice == 1:
            lib.add_book()
        elif choice == 2:
            lib.search()
        elif choice == 3:
            lib.borrow()
        elif choice == 4:
            lib.return_book()
        elif choice == 5:
            break
        else:
            print("Invalid choice!")


library_system()