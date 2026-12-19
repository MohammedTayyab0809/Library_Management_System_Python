# Library Management System (Console, Python)

A small console application for managing a library's books: add them, search them, borrow them, return them and list them. It is a learning project (Project 0) built to practise splitting a program across multiple files and deciding which part of the code owns which job.

The code is written in plain Python with no external libraries and keeps all data in memory, so nothing is saved after the program exits.

## Features

- Add a book with a title, author, numeric ID and quantity
- Search a book by ID
- Borrow a book (reduces its quantity by 1)
- Return a book (increases its quantity by 1)
- Display all books with their quantities
- Menu-driven interface that repeats until you choose Exit

## Requirements

- Python 3.10 or newer (the menu uses `match` / `case`)
- No other packages to install

## Project structure

```
library-management-system/
  library.py   # book data and the library rules (add, search, display, borrow, return)
  main.py      # the menu and program loop; this is the file you run
  README.md
```

- `main.py` shows the menu, reads the user's choice and calls the matching function in `library.py`.
- `library.py` holds the list of books, the borrow limit and all the functions that work with them. `main.py` loads it with `import library`.

## How to run

1. Put `library.py` and `main.py` in the same folder.
2. Open a terminal in that folder.
3. Run:

```
python main.py
```

On some systems the command is `python3 main.py`.

## How to use

The menu looks like this:

```
====Library Management System Menu====
1. Add Book
2. Search Book by id
3. Borrow Book
4. Return Book
5. Display Books
6. Exit
```

Type a number from 1 to 6 and press Enter.

| Option | What it does |
|---|---|
| 1. Add Book | Asks for title, author, ID and quantity, then stores the book |
| 2. Search Book by id | Asks for an ID and shows the book's title and ID, or says it is not available |
| 3. Borrow Book | Asks for an ID and borrows one copy if the rules allow it |
| 4. Return Book | Asks for an ID and returns one copy if something is borrowed |
| 5. Display Books | Prints every book with title, author, ID and quantity |
| 6. Exit | Prints "GoodBye!" and ends the program |

### Example session

```
Enter your choice (1-6): 1
Enter the book Title: Atomic Habits
Enter the book Author: James Clear
Enter the book ID: 1
Enter the quantity of the book: 3
Book added successfully

Enter your choice (1-6): 3
Enter the ID of the book you need to borrow: 1
Book Atomic Habits borrowed successfully

Enter your choice (1-6): 5
---------------------------------------------------
Name:Atomic Habits | Author: James Clear | ID: 1 | Quantity: 2
---------------------------------------------------
```

## How it works

### Data

Books are kept in a list called `books`. Each book is a dictionary:

```python
{"title": "Atomic Habits", "author": "James Clear", "book_id": 1, "book_quantity": 3}
```

The borrow limit is a single number, `max_borrow_limit`, which starts at 10. Borrowing a book lowers it by 1 and returning a book raises it by 1.

### Functions in `library.py`

| Function | Job |
|---|---|
| `get_int(prompt)` | Keeps asking until the user types a whole number, then returns it |
| `insertBook()` | Reads book details, rejects a duplicate ID, then adds the book |
| `search_book()` | Finds a book by ID and prints it |
| `displayBook()` | Prints every book |
| `borrow_book()` | Applies the borrow rules and updates quantity and limit |
| `return_book()` | Checks something is borrowed, then returns the copy |

### Rules

**Adding a book**
1. The ID must be a number.
2. The ID must not already exist.
3. The quantity must be a number.
4. Only then is the book stored.

**Borrowing a book**
1. The ID must belong to an existing book.
2. The borrow limit must not be 0.
3. The book must be in stock.
4. Only then are the quantity and the limit reduced.

**Returning a book**
1. Something must be borrowed.
2. The ID must belong to an existing book.
3. Only then are the quantity and the limit increased.

Each function checks first and changes data last, so a failed check never leaves the data half-changed.

### Input handling

- The menu choice and every ID or quantity prompt only accept whole numbers. Typing letters shows "Please enter a number." and asks again instead of crashing.
- A number outside 1-6 in the menu shows "Invalid choice."

## Known limitations

These are deliberate limits of version 1, not hidden bugs:

- **One borrow limit for the whole library.** There are no members, so the limit of 10 is shared by everyone instead of belonging to a person.
- **No record of what is borrowed.** The program stores only quantities and one counter, so it cannot tell which book was borrowed. It will accept returning a book other than the one that was borrowed.
- **Negative quantities are accepted** when adding a book.
- **No saving.** All data is lost when the program closes.
- **Every function mixes input, logic and printing.** Asking the user and applying the rules are two separate jobs that live in the same functions.

## Planned next version (v2)

- Add a **Member** (a person with an ID and name) and a **Loan** (a record that a member has borrowed a book).
- A loan stores only references to a member and a book, not copies of their data.
- The borrow limit belongs to each member, and borrowed counts come from the list of loans instead of a counter.
- Move all asking and printing into `main.py`, so `library.py` only stores data and applies rules.
- Add checks for negative quantities.

## What this project practises

- Splitting code across files with `import`
- Lists and dictionaries
- Functions that return values
- `try` / `except` for bad input, written once in a helper
- Checking first and changing data last
- Predicting the output before running and testing with more than one item

## Author

Mohammed Tayyab, 2nd-year CSE student, built as part of learning Python backend development.
