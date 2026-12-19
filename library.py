books = []
max_borrow_limit = 10

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a number.")

def insertBook():
    title = input("Enter the book Title: ")
    author = input("Enter the book Author: ")
    id = get_int("Enter the book ID: ")
    for book in books:
        if id == book["book_id"]:
            print("The entered book id is already present please enter a valid book id.")
            return
    quantity = get_int("Enter the quantity of the book: ")

    book = {"title" : title, "author" : author, "book_id" : id, "book_quantity" : quantity}
    books.append(book)

    print("Book added successfully")

def search_book():
    search_id = get_int("Enter the book id: ")
    for book in books:
        if book["book_id"] == search_id:
            print("-----------------------------------------------------------------------")
            print(f'Title: {book["title"]} | ID: {book["book_id"]}')
            print("-----------------------------------------------------------------------")
            return
    print("Entered book ID isn't available")

def displayBook():
    for book in books:
        print('---------------------------------------------------')
        print(f'Name:{book["title"]} | Author: {book["author"]} | ID: {book["book_id"]} | Quantity: {book["book_quantity"]}')
        print('---------------------------------------------------')

def borrow_book():
    global max_borrow_limit

    borrow_id = get_int("Enter the ID of the book you need to borrow: ")
    for book in books:
        if borrow_id == book["book_id"]:
            if max_borrow_limit == 0:
                print("You have reached your borrow limit.")
                return
            if book["book_quantity"] == 0:
                print("The book is currently out of stock")
                return

            book["book_quantity"] -= 1
            max_borrow_limit -= 1
            print(f'Book {book["title"]} borrowed successfully')
            return
    print("Please enter a valid book id.")

def return_book():
    global max_borrow_limit

    if max_borrow_limit == 10:
        print("You haven't borrowed any books.")
        return

    return_id = get_int("Enter the book ID you wish to return: ")
    for book in books:
        if return_id == book["book_id"]:
            book["book_quantity"] += 1
            max_borrow_limit += 1
            print(f'Book {book["title"]} returned successfully')
            return
    print("Please enter a valid book ID to return.")