#check list of books. allow user to
#issue a book
# return a book
# check listinput fine of rs1 after 15 days
# view available books


books = ["Maths", "Physics", "Python", "DBMS"]
issued_books = {}

while True:
    print("\n1. View available books")
    print("2. Issue a book")
    print("3. Return a book")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Available books:")
        for book in books:
            print(book)

    elif choice == 2:
        name = input("Enter your name: ")
        book = input("Enter book name to issue: ")

        if book in books:
            books.remove(book)
            issued_books[name] = book
            print("Book issued successfully")
        else:
            print("Book not available")

    elif choice == 3:
        name = input("Enter your name: ")

        if name in issued_books:
            days = int(input("Enter number of days kept: "))
            book = issued_books[name]
            books.append(book)
            del issued_books[name]

            if days > 15:
                fine = days - 15
                print("Late fine: Rs", fine)
            else:
                print("No fine")

            print("Book returned successfully")
        else:
            print("No book issued on this name")

    elif choice == 4:
        print("Thank you")
        break

    else:
        print("Invalid choice")
