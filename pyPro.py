class Book:
    def __init__(self):
        self.books = {}

    def add_book(self):
        name = input("Enter book name: ")
        quantity = int(input("Enter quantity: "))
        self.books[name] = quantity
        print("Book added successfully!")

    def view_books(self):
        if not self.books:
            print("No books available.")
        else:
            for name, qty in self.books.items():
                print(name + ":" + str(qty))


class Library(Book):
    def __init__(self):
        super().__init__()

    def issue_book(self):
        name = input("Enter book name: ") 
        if name not in self.books:
            print("Book not found!")
        elif self.books[name] == 0:
            print("Out of stock!")
        else:
            self.books[name] -= 1
            print("Book issued successfully!")

    def return_book(self):
        name = input("Enter book name: ")
        if name not in self.books:
            print("Book not found!")
        else:
            self.books[name] += 1
            print("Book returned successfully!")

    def menu(self):
        while True:
            print("\n1. Add Book")
            print("2. View Books")
            print("3. Issue Book")
            print("4. Return Book")
            print("5. Exit")

            choice = input("Enter choice: ")

            if choice == '1':
                self.add_book()
            elif choice == '2':
                self.view_books()
            elif choice == '3':
                self.issue_book()
            elif choice == '4':
                self.return_book()
            elif choice == '5':
                print("Thank you!")
                break
            else:
                print("Invalid choice!")


lib = Library()
lib.menu()