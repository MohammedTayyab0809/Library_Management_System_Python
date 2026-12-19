import library

while True:
    print('\n\n====Library Management System Menu====')
    print("1. Add Book")
    print("2. Search Book by id")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Display Books")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice (1-6): "))
    except ValueError:
        print("Please enter a number from 1 to 6.")
        continue

    match choice:
        case 1:
            library.insertBook()
        case 2:
            library.search_book()
        case 3:
            library.borrow_book()
        case 4:
            library.return_book()
        case 5:
            library.displayBook()
        case 6:
            print("GoodBye!")
            break
        case _:
            print("Invalid choice.")

